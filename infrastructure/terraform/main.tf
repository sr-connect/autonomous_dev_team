# Autonomous Development Team Infrastructure
# Terraform configuration for Google Cloud Platform

terraform {
  required_version = ">= 1.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
    google-beta = {
      source  = "hashicorp/google-beta"
      version = "~> 5.0"
    }
  }
}

# Configure the Google Cloud Provider
provider "google" {
  project = var.project_id
  region  = var.region
  zone    = var.zone
}

provider "google-beta" {
  project = var.project_id
  region  = var.region
  zone    = var.zone
}

# Data sources
data "google_client_config" "default" {}

# Enable required APIs
resource "google_project_service" "required_apis" {
  for_each = toset([
    "cloudbuild.googleapis.com",
    "run.googleapis.com",
    "artifactregistry.googleapis.com",
    "containerregistry.googleapis.com",
    "compute.googleapis.com",
    "aiplatform.googleapis.com",
    "bigquery.googleapis.com",
    "storage.googleapis.com",
    "monitoring.googleapis.com",
    "logging.googleapis.com",
    "secretmanager.googleapis.com",
    "cloudtrace.googleapis.com",
  ])

  project = var.project_id
  service = each.value

  disable_dependent_services = true
  disable_on_destroy         = false
}

# Storage bucket for deployment artifacts
resource "google_storage_bucket" "deployment_artifacts" {
  name     = "${var.project_id}-autonomous-dev-artifacts"
  location = var.region

  uniform_bucket_level_access = true
  force_destroy              = true

  versioning {
    enabled = true
  }

  lifecycle_rule {
    condition {
      age = 30
    }
    action {
      type = "Delete"
    }
  }

  depends_on = [google_project_service.required_apis]
}

# Artifact Registry for container images
resource "google_artifact_registry_repository" "autonomous_dev_repo" {
  location      = var.region
  repository_id = "autonomous-dev-team"
  description   = "Container repository for autonomous development team"
  format        = "DOCKER"

  depends_on = [google_project_service.required_apis]
}

# Service Account for Cloud Run
resource "google_service_account" "cloud_run_sa" {
  account_id   = "autonomous-dev-cloud-run"
  display_name = "Autonomous Dev Team Cloud Run Service Account"
  description  = "Service account for Cloud Run services"
}

# IAM roles for the service account
resource "google_project_iam_member" "cloud_run_sa_roles" {
  for_each = toset([
    "roles/aiplatform.user",
    "roles/bigquery.dataViewer",
    "roles/bigquery.jobUser",
    "roles/storage.objectViewer",
    "roles/secretmanager.secretAccessor",
    "roles/monitoring.metricWriter",
    "roles/logging.logWriter",
    "roles/cloudtrace.agent",
  ])

  project = var.project_id
  role    = each.value
  member  = "serviceAccount:${google_service_account.cloud_run_sa.email}"
}

# Secret Manager secrets
resource "google_secret_manager_secret" "app_secrets" {
  for_each = {
    "jira-api-token"     = "Jira API token"
    "github-token"       = "GitHub API token"
    "secret-key"         = "Application secret key"
    "encryption-key"     = "Data encryption key"
    "jwt-secret-key"     = "JWT signing key"
    "password-salt"      = "Password hashing salt"
    "slack-webhook-url"  = "Slack webhook URL"
  }

  secret_id = each.key
  
  labels = {
    app = "autonomous-dev-team"
  }

  replication {
    auto {}
  }

  depends_on = [google_project_service.required_apis]
}

# Cloud SQL instance for PostgreSQL
resource "google_sql_database_instance" "postgres" {
  name             = "autonomous-dev-postgres"
  database_version = "POSTGRES_15"
  region           = var.region

  settings {
    tier              = var.db_tier
    availability_type = "ZONAL"
    disk_size         = 20
    disk_type         = "PD_SSD"
    disk_autoresize   = true

    database_flags {
      name  = "log_checkpoints"
      value = "on"
    }

    database_flags {
      name  = "log_connections"
      value = "on"
    }

    database_flags {
      name  = "log_disconnections"
      value = "on"
    }

    backup_configuration {
      enabled                        = true
      start_time                     = "02:00"
      point_in_time_recovery_enabled = true
      backup_retention_settings {
        retained_backups = 7
      }
    }

    ip_configuration {
      ipv4_enabled    = true
      private_network = google_compute_network.vpc.id
      require_ssl     = true
    }

    maintenance_window {
      day          = 7
      hour         = 3
      update_track = "stable"
    }
  }

  deletion_protection = false

  depends_on = [
    google_project_service.required_apis,
    google_compute_network.vpc,
    google_compute_global_address.private_ip_address,
    google_service_networking_connection.private_vpc_connection,
  ]
}

# Database
resource "google_sql_database" "autonomous_dev_db" {
  name     = "autonomous_dev"
  instance = google_sql_database_instance.postgres.name
}

# Database user
resource "google_sql_user" "autonomous_dev_user" {
  name     = "autonomous_dev"
  instance = google_sql_database_instance.postgres.name
  password = var.db_password
}

# VPC Network
resource "google_compute_network" "vpc" {
  name                    = "autonomous-dev-vpc"
  auto_create_subnetworks = false
  mtu                     = 1460
}

# Subnet
resource "google_compute_subnetwork" "subnet" {
  name          = "autonomous-dev-subnet"
  ip_cidr_range = "10.0.0.0/24"
  region        = var.region
  network       = google_compute_network.vpc.id

  secondary_ip_range {
    range_name    = "pods"
    ip_cidr_range = "10.1.0.0/16"
  }

  secondary_ip_range {
    range_name    = "services"
    ip_cidr_range = "10.2.0.0/16"
  }
}

# Private IP address for VPC peering
resource "google_compute_global_address" "private_ip_address" {
  name          = "private-ip-address"
  purpose       = "VPC_PEERING"
  address_type  = "INTERNAL"
  prefix_length = 16
  network       = google_compute_network.vpc.id
}

# VPC connection for Cloud SQL
resource "google_service_networking_connection" "private_vpc_connection" {
  network                 = google_compute_network.vpc.id
  service                 = "servicenetworking.googleapis.com"
  reserved_peering_ranges = [google_compute_global_address.private_ip_address.name]
}

# Cloud Run service for the web application
resource "google_cloud_run_service" "autonomous_dev_web" {
  name     = "autonomous-dev-web"
  location = var.region

  template {
    metadata {
      annotations = {
        "autoscaling.knative.dev/maxScale"        = "10"
        "autoscaling.knative.dev/minScale"        = "1"
        "run.googleapis.com/cloudsql-instances"   = google_sql_database_instance.postgres.connection_name
        "run.googleapis.com/vpc-access-connector" = google_vpc_access_connector.connector.name
        "run.googleapis.com/vpc-access-egress"    = "all-traffic"
      }
    }

    spec {
      service_account_name = google_service_account.cloud_run_sa.email

      containers {
        image = "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:latest"

        ports {
          container_port = 8000
        }

        resources {
          limits = {
            cpu    = "2"
            memory = "4Gi"
          }
        }

        env {
          name  = "GOOGLE_CLOUD_PROJECT"
          value = var.project_id
        }

        env {
          name  = "GOOGLE_CLOUD_LOCATION"
          value = var.region
        }

        env {
          name  = "DATABASE_URL"
          value = "postgresql://${google_sql_user.autonomous_dev_user.name}:${var.db_password}@${google_sql_database_instance.postgres.private_ip_address}:5432/${google_sql_database.autonomous_dev_db.name}"
        }

        env {
          name = "SECRET_KEY"
          value_from {
            secret_key_ref {
              name = google_secret_manager_secret.app_secrets["secret-key"].secret_id
              key  = "latest"
            }
          }
        }

        env {
          name = "JIRA_API_TOKEN"
          value_from {
            secret_key_ref {
              name = google_secret_manager_secret.app_secrets["jira-api-token"].secret_id
              key  = "latest"
            }
          }
        }

        env {
          name = "GITHUB_TOKEN"
          value_from {
            secret_key_ref {
              name = google_secret_manager_secret.app_secrets["github-token"].secret_id
              key  = "latest"
            }
          }
        }

        env {
          name  = "LOG_LEVEL"
          value = var.log_level
        }

        env {
          name  = "ENABLE_COMPLIANCE_MODE"
          value = "true"
        }

        env {
          name  = "ENABLE_BANKING_FEATURES"
          value = "true"
        }
      }
    }
  }

  traffic {
    percent         = 100
    latest_revision = true
  }

  depends_on = [
    google_project_service.required_apis,
    google_sql_database_instance.postgres,
    google_vpc_access_connector.connector,
  ]
}

# VPC Connector for Cloud Run
resource "google_vpc_access_connector" "connector" {
  name          = "autonomous-dev-connector"
  region        = var.region
  ip_cidr_range = "10.8.0.0/28"
  network       = google_compute_network.vpc.name
  
  min_instances = 2
  max_instances = 3

  depends_on = [google_project_service.required_apis]
}

# IAM policy for Cloud Run (allow public access)
resource "google_cloud_run_service_iam_member" "public_access" {
  location = google_cloud_run_service.autonomous_dev_web.location
  project  = google_cloud_run_service.autonomous_dev_web.project
  service  = google_cloud_run_service.autonomous_dev_web.name
  role     = "roles/run.invoker"
  member   = "allUsers"
}

# Cloud Build trigger for CI/CD
resource "google_cloudbuild_trigger" "github_trigger" {
  count = var.github_repo_owner != "" && var.github_repo_name != "" ? 1 : 0

  name        = "autonomous-dev-ci-cd"
  description = "Trigger for autonomous development team CI/CD"

  github {
    owner = var.github_repo_owner
    name  = var.github_repo_name
    
    push {
      branch = "^main$"
    }
  }

  build {
    step {
      name = "gcr.io/cloud-builders/docker"
      args = [
        "build",
        "-t", "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:$COMMIT_SHA",
        "-t", "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:latest",
        "."
      ]
    }

    step {
      name = "gcr.io/cloud-builders/docker"
      args = [
        "push",
        "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:$COMMIT_SHA"
      ]
    }

    step {
      name = "gcr.io/cloud-builders/docker"
      args = [
        "push",
        "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:latest"
      ]
    }

    step {
      name = "gcr.io/cloud-builders/gcloud"
      args = [
        "run", "deploy", "autonomous-dev-web",
        "--image", "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:$COMMIT_SHA",
        "--region", var.region,
        "--platform", "managed"
      ]
    }
  }

  depends_on = [google_project_service.required_apis]
}

# Monitoring and Alerting
resource "google_monitoring_notification_channel" "email" {
  display_name = "Email Notifications"
  type         = "email"
  
  labels = {
    email_address = var.notification_email
  }

  depends_on = [google_project_service.required_apis]
}

# Uptime check for the web application
resource "google_monitoring_uptime_check_config" "web_uptime" {
  display_name = "Autonomous Dev Web Uptime"
  timeout      = "10s"
  period       = "300s"

  http_check {
    path         = "/api/health"
    port         = "443"
    use_ssl      = true
    validate_ssl = true
  }

  monitored_resource {
    type = "uptime_url"
    labels = {
      project_id = var.project_id
      host       = google_cloud_run_service.autonomous_dev_web.status[0].url
    }
  }

  depends_on = [
    google_project_service.required_apis,
    google_cloud_run_service.autonomous_dev_web,
  ]
}

# Alert policy for uptime
resource "google_monitoring_alert_policy" "uptime_alert" {
  display_name = "Autonomous Dev Web Down"
  combiner     = "OR"
  
  conditions {
    display_name = "Uptime check failed"
    
    condition_threshold {
      filter          = "metric.type=\"monitoring.googleapis.com/uptime_check/check_passed\" AND resource.type=\"uptime_url\""
      duration        = "300s"
      comparison      = "COMPARISON_EQUAL"
      threshold_value = 0
    }
  }

  notification_channels = [google_monitoring_notification_channel.email.name]

  alert_strategy {
    auto_close = "1800s"
  }

  depends_on = [google_project_service.required_apis]
}

# BigQuery dataset for analytics
resource "google_bigquery_dataset" "autonomous_dev_analytics" {
  dataset_id                  = "autonomous_dev_analytics"
  friendly_name               = "Autonomous Development Analytics"
  description                 = "Analytics data for autonomous development workflows"
  location                    = var.region
  default_table_expiration_ms = 3600000 # 1 hour

  access {
    role          = "OWNER"
    user_by_email = google_service_account.cloud_run_sa.email
  }

  labels = {
    app = "autonomous-dev-team"
  }

  depends_on = [google_project_service.required_apis]
}