# Terraform Variables for Autonomous Development Team Infrastructure

variable "project_id" {
  description = "The Google Cloud Project ID"
  type        = string
}

variable "region" {
  description = "The Google Cloud region"
  type        = string
  default     = "us-central1"
}

variable "zone" {
  description = "The Google Cloud zone"
  type        = string
  default     = "us-central1-a"
}

variable "environment" {
  description = "Environment name (dev, staging, prod)"
  type        = string
  default     = "dev"
  
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be one of: dev, staging, prod."
  }
}

# Database Configuration
variable "db_tier" {
  description = "The machine type for the Cloud SQL instance"
  type        = string
  default     = "db-f1-micro"
  
  validation {
    condition = contains([
      "db-f1-micro", "db-g1-small", "db-n1-standard-1", 
      "db-n1-standard-2", "db-n1-standard-4", "db-n1-standard-8"
    ], var.db_tier)
    error_message = "Database tier must be a valid Cloud SQL machine type."
  }
}

variable "db_password" {
  description = "Password for the PostgreSQL database user"
  type        = string
  sensitive   = true
}

# Application Configuration
variable "log_level" {
  description = "Application log level"
  type        = string
  default     = "INFO"
  
  validation {
    condition     = contains(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"], var.log_level)
    error_message = "Log level must be one of: DEBUG, INFO, WARNING, ERROR, CRITICAL."
  }
}

variable "min_instances" {
  description = "Minimum number of Cloud Run instances"
  type        = number
  default     = 1
  
  validation {
    condition     = var.min_instances >= 0 && var.min_instances <= 100
    error_message = "Minimum instances must be between 0 and 100."
  }
}

variable "max_instances" {
  description = "Maximum number of Cloud Run instances"
  type        = number
  default     = 10
  
  validation {
    condition     = var.max_instances >= 1 && var.max_instances <= 1000
    error_message = "Maximum instances must be between 1 and 1000."
  }
}

variable "cpu_limit" {
  description = "CPU limit for Cloud Run containers"
  type        = string
  default     = "2"
  
  validation {
    condition = contains([
      "0.08", "0.17", "0.25", "0.33", "0.5", "0.58", "0.67", "0.75", "0.83", 
      "1", "1.17", "1.25", "1.33", "1.5", "1.58", "1.67", "1.75", "1.83", 
      "2", "2.5", "3", "4"
    ], var.cpu_limit)
    error_message = "CPU limit must be a valid Cloud Run CPU allocation."
  }
}

variable "memory_limit" {
  description = "Memory limit for Cloud Run containers"
  type        = string
  default     = "4Gi"
  
  validation {
    condition = can(regex("^[0-9]+(Mi|Gi)$", var.memory_limit))
    error_message = "Memory limit must be in format like '512Mi' or '2Gi'."
  }
}

# External Integrations
variable "github_repo_owner" {
  description = "GitHub repository owner for CI/CD triggers"
  type        = string
  default     = ""
}

variable "github_repo_name" {
  description = "GitHub repository name for CI/CD triggers"
  type        = string
  default     = ""
}

variable "jira_url" {
  description = "Jira instance URL"
  type        = string
  default     = ""
}

variable "github_org" {
  description = "GitHub organization name"
  type        = string
  default     = "ai-dev-team"
}

# Monitoring and Alerting
variable "notification_email" {
  description = "Email address for monitoring notifications"
  type        = string
  default     = "admin@autonomous-team.ai"
}

variable "enable_monitoring" {
  description = "Enable monitoring and alerting"
  type        = bool
  default     = true
}

variable "enable_backup" {
  description = "Enable database backups"
  type        = bool
  default     = true
}

# Security Configuration
variable "enable_ssl" {
  description = "Enable SSL/TLS for database connections"
  type        = bool
  default     = true
}

variable "allowed_ip_ranges" {
  description = "List of IP ranges allowed to access the application"
  type        = list(string)
  default     = ["0.0.0.0/0"] # Allow all IPs by default (should be restricted in production)
}

# Feature Flags
variable "enable_compliance_mode" {
  description = "Enable banking compliance features"
  type        = bool
  default     = true
}

variable "enable_banking_features" {
  description = "Enable banking-specific features"
  type        = bool
  default     = true
}

variable "enable_security_audit" {
  description = "Enable security auditing features"
  type        = bool
  default     = true
}

variable "enable_tracing" {
  description = "Enable distributed tracing"
  type        = bool
  default     = true
}

# Resource Labels
variable "labels" {
  description = "Labels to apply to all resources"
  type        = map(string)
  default = {
    project     = "autonomous-dev-team"
    environment = "dev"
    managed_by  = "terraform"
  }
}

# Advanced Configuration
variable "vpc_cidr" {
  description = "CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/24"
  
  validation {
    condition     = can(cidrhost(var.vpc_cidr, 0))
    error_message = "VPC CIDR must be a valid CIDR block."
  }
}

variable "pods_cidr" {
  description = "CIDR block for Kubernetes pods"
  type        = string
  default     = "10.1.0.0/16"
  
  validation {
    condition     = can(cidrhost(var.pods_cidr, 0))
    error_message = "Pods CIDR must be a valid CIDR block."
  }
}

variable "services_cidr" {
  description = "CIDR block for Kubernetes services"
  type        = string
  default     = "10.2.0.0/16"
  
  validation {
    condition     = can(cidrhost(var.services_cidr, 0))
    error_message = "Services CIDR must be a valid CIDR block."
  }
}

variable "connector_cidr" {
  description = "CIDR block for VPC connector"
  type        = string
  default     = "10.8.0.0/28"
  
  validation {
    condition     = can(cidrhost(var.connector_cidr, 0))
    error_message = "Connector CIDR must be a valid CIDR block."
  }
}

# Cost Management
variable "budget_amount" {
  description = "Monthly budget amount in USD"
  type        = number
  default     = 100
  
  validation {
    condition     = var.budget_amount > 0
    error_message = "Budget amount must be greater than 0."
  }
}

variable "budget_threshold_rules" {
  description = "Budget threshold rules for alerts"
  type = list(object({
    threshold_percent = number
    spend_basis       = string
  }))
  default = [
    {
      threshold_percent = 0.8
      spend_basis       = "CURRENT_SPEND"
    },
    {
      threshold_percent = 0.9
      spend_basis       = "CURRENT_SPEND"
    },
    {
      threshold_percent = 1.0
      spend_basis       = "CURRENT_SPEND"
    }
  ]
}