variable "bucket_name" {
  description = "Nome globalmente unico do bucket S3 do projeto"
  type        = string
}

variable "lab_role_arn" {
  description = "ARN da role LabRole disponibilizada pelo AWS Academy"
  type        = string
}