# Terraform Outputs for Autonomous Development Team Infrastructure

# Application URLs
output "web_app_url" {
  description = "URL of the deployed web application"
  value       = google_cloud_run_service.autonomous_dev_web.status[0].url
}

output "health_check_url" {
  description = "Health check endpoint URL"
  value       = "${google_cloud_run_service.autonomous_dev_web.status[0].url}/api/health"
}

# Database Information
output "database_connection_name" {
  description = "Cloud SQL instance connection name"
  value       = google_sql_database_instance.postgres.connection_name
}

output "database_private_ip" {
  description = "Private IP address of the database"
  value       = google_sql_database_instance.postgres.private_ip_address
  sensitive   = true
}

output "database_name" {
  description = "Database name"
  value       = google_sql_database.autonomous_dev_db.name
}

output "database_user" {
  description = "Database user name"
  value       = google_sql_user.autonomous_dev_user.name
}

# Storage Information
output "artifacts_bucket_name" {
  description = "Name of the artifacts storage bucket"
  value       = google_storage_bucket.deployment_artifacts.name
}

output "artifacts_bucket_url" {
  description = "URL of the artifacts storage bucket"
  value       = google_storage_bucket.deployment_artifacts.url
}

# Container Registry
output "artifact_registry_repository" {
  description = "Artifact Registry repository for container images"
  value       = google_artifact_registry_repository.autonomous_dev_repo.name
}

output "container_image_base_url" {
  description = "Base URL for container images"
  value       = "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}"
}

# Service Account Information
output "cloud_run_service_account_email" {
  description = "Email of the Cloud Run service account"
  value       = google_service_account.cloud_run_sa.email
}

# Network Information
output "vpc_network_name" {
  description = "Name of the VPC network"
  value       = google_compute_network.vpc.name
}

output "vpc_network_id" {
  description = "ID of the VPC network"
  value       = google_compute_network.vpc.id
}

output "subnet_name" {
  description = "Name of the subnet"
  value       = google_compute_subnetwork.subnet.name
}

output "vpc_connector_name" {
  description = "Name of the VPC connector"
  value       = google_vpc_access_connector.connector.name
}

# Secret Manager
output "secret_manager_secrets" {
  description = "List of Secret Manager secret names"
  value       = [for secret in google_secret_manager_secret.app_secrets : secret.secret_id]
}

# Monitoring
output "monitoring_notification_channel" {
  description = "Monitoring notification channel name"
  value       = google_monitoring_notification_channel.email.name
}

output "uptime_check_name" {
  description = "Uptime check configuration name"
  value       = google_monitoring_uptime_check_config.web_uptime.name
}

# BigQuery
output "analytics_dataset_id" {
  description = "BigQuery dataset ID for analytics"
  value       = google_bigquery_dataset.autonomous_dev_analytics.dataset_id
}

# CI/CD Information
output "cloud_build_trigger_name" {
  description = "Cloud Build trigger name"
  value       = var.github_repo_owner != "" && var.github_repo_name != "" ? google_cloudbuild_trigger.github_trigger[0].name : null
}

# Project Information
output "project_id" {
  description = "Google Cloud Project ID"
  value       = var.project_id
}

output "region" {
  description = "Google Cloud region"
  value       = var.region
}

output "zone" {
  description = "Google Cloud zone"
  value       = var.zone
}

# Environment Configuration
output "environment" {
  description = "Environment name"
  value       = var.environment
}

# Deployment Commands
output "deployment_commands" {
  description = "Commands to deploy the application"
  value = {
    docker_build = "docker build -t ${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:latest ."
    docker_push  = "docker push ${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:latest"
    cloud_run_deploy = "gcloud run deploy autonomous-dev-web --image ${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:latest --region ${var.region} --platform managed"
  }
}

# Configuration for the application
output "application_config" {
  description = "Environment variables for the application"
  value = {
    GOOGLE_CLOUD_PROJECT    = var.project_id
    GOOGLE_CLOUD_LOCATION   = var.region
    DATABASE_CONNECTION_NAME = google_sql_database_instance.postgres.connection_name
    ARTIFACTS_BUCKET        = google_storage_bucket.deployment_artifacts.name
    VPC_CONNECTOR          = google_vpc_access_connector.connector.name
    LOG_LEVEL              = var.log_level
    ENABLE_COMPLIANCE_MODE = var.enable_compliance_mode
    ENABLE_BANKING_FEATURES = var.enable_banking_features
    ENABLE_SECURITY_AUDIT  = var.enable_security_audit
    ENABLE_TRACING         = var.enable_tracing
  }
  sensitive = false
}

# Database Connection String Template
output "database_url_template" {
  description = "Database URL template (requires password substitution)"
  value       = "postgresql://${google_sql_user.autonomous_dev_user.name}:PASSWORD@${google_sql_database_instance.postgres.private_ip_address}:5432/${google_sql_database.autonomous_dev_db.name}"
  sensitive   = true
}

# Kubernetes Configuration (if using GKE)
output "kubernetes_config" {
  description = "Kubernetes configuration for deployment"
  value = {
    namespace    = "autonomous-dev-team"
    service_name = "autonomous-dev-web"
    image_url    = "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.autonomous_dev_repo.repository_id}/autonomous-dev-web:latest"
  }
}

# Security Information
output "security_configuration" {
  description = "Security configuration summary"
  value = {
    ssl_enabled               = var.enable_ssl
    vpc_private_access       = true
    secret_manager_enabled   = true
    iam_service_account      = google_service_account.cloud_run_sa.email
    artifact_registry_secured = true
  }
}

# Cost Management
output "cost_management" {
  description = "Cost management configuration"
  value = {
    budget_amount           = var.budget_amount
    resource_labels        = var.labels
    auto_scaling_enabled   = true
    min_instances         = var.min_instances
    max_instances         = var.max_instances
  }
}

# ADK Deployment Configuration
output "adk_deployment_config" {
  description = "Configuration for ADK agent deployment"
  value = {
    project             = var.project_id
    location           = var.region
    staging_bucket     = google_storage_bucket.deployment_artifacts.name
    display_name       = "autonomous-dev-team"
    service_account    = google_service_account.cloud_run_sa.email
  }
}