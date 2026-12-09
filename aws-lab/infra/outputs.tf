
output "glue_database_name" {
  description = "Nome do banco de dados no Glue Catalog"
  value       = aws_glue_catalog_database.mercadofacil.name
}

output "glue_job_name" {
  description = "Nome do Glue Job"
  value       = aws_glue_job.mercadofacil.name
}

output "glue_crawler_name" {
  description = "Nome do Glue Crawler"
  value       = aws_glue_crawler.mercadofacil.name
}

output "s3_bucket_name" {
  description = "Nome do bucket S3 do projeto"
  value       = var.bucket_name
}
