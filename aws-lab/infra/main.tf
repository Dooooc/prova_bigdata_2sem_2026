
# Bucket S3 gerenciado por AWS CLI através do terraform_data.
# Alternativa ao aws_s3_bucket devido às restrições SCP do Learner Lab.

resource "terraform_data" "s3_bucket" {
  input            = var.bucket_name
  triggers_replace = [var.bucket_name]

  provisioner "local-exec" {
    interpreter = ["PowerShell", "-Command"]

    command = <<-EOT
      $ErrorActionPreference = "Stop"

      aws s3api head-bucket --bucket "${var.bucket_name}" 2>$null

      if ($LASTEXITCODE -ne 0) {
        aws s3api create-bucket --bucket "${var.bucket_name}" --region us-east-1
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
      }

      aws s3api put-public-access-block `
        --bucket "${var.bucket_name}" `
        --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true

      if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

      aws s3api put-bucket-encryption `
        --bucket "${var.bucket_name}" `
        --server-side-encryption-configuration 'Rules=[{ApplyServerSideEncryptionByDefault={SSEAlgorithm=AES256}}]'

      if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    EOT
  }

  provisioner "local-exec" {
    when        = destroy
    interpreter = ["PowerShell", "-Command"]

    command = <<-EOT
      aws s3 rb "s3://${self.input}" --force
      if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    EOT
  }
}

# Banco de dados do Glue Catalog
resource "aws_glue_catalog_database" "mercadofacil" {
  name        = "mercadofacil"
  description = "Catalogo de dados do projeto MercadoFacil"
}

# Job ETL do AWS Glue
resource "aws_glue_job" "mercadofacil" {
  name         = "mercadofacil-etl"
  role_arn     = var.lab_role_arn
  glue_version = "4.0"

  depends_on = [terraform_data.s3_bucket]

  command {
    name            = "glueetl"
    script_location = "s3://${var.bucket_name}/scripts/mercadofacil_glue.py"
    python_version  = "3"
  }

  worker_type       = "G.1X"
  number_of_workers = 2
  timeout           = 20

  default_arguments = {
    "--job-language"                     = "python"
    "--enable-metrics"                   = "true"
    "--enable-continuous-cloudwatch-log" = "true"
    "--TempDir"                          = "s3://${var.bucket_name}/temp/"
    "--RAW_PATH"                         = "s3://${var.bucket_name}/raw/"
    "--SILVER_PATH"                      = "s3://${var.bucket_name}/silver/"
    "--GOLD_PATH"                        = "s3://${var.bucket_name}/gold/"
    "--QUARANTINE_PATH"                  = "s3://${var.bucket_name}/quarantine/"
  }
}

# Crawler para catalogar as tabelas Gold
resource "aws_glue_crawler" "mercadofacil" {
  name          = "mercadofacil-gold-crawler"
  role          = var.lab_role_arn
  database_name = aws_glue_catalog_database.mercadofacil.name

  depends_on = [terraform_data.s3_bucket]

  s3_target {
    path = "s3://${var.bucket_name}/gold/"
  }

  schema_change_policy {
    delete_behavior = "LOG"
    update_behavior = "UPDATE_IN_DATABASE"
  }
}
