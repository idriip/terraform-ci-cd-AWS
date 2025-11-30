variable "aws_region" {
  description = "AWS region to deploy into"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name prefix"
  type        = string
  default     = "chemira-cloud-demo"
}

variable "db_username" {
  description = "Database master username"
  type        = string
}

variable "db_password" {
  description = "Database master password"
  type        = string
  sensitive   = true
}

variable "backup_bucket_name" {
  description = "Name of the S3 bucket for backups"
  type        = string
}

variable "container_image" {
  description = "Container image URI for the app"
  type        = string
}
