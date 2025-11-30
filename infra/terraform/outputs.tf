output "alb_dns_name" {
  value       = aws_lb.app.dns_name
  description = "DNS name of the application load balancer"
}

output "db_endpoint" {
  value       = aws_db_instance.this.address
  description = "RDS endpoint"
}

output "backup_bucket_name" {
  value       = aws_s3_bucket.backup.bucket
  description = "Backup S3 bucket name"
}
