$ErrorActionPreference = "Stop"

$jobName = "mercadofacil-etl"
$region = "us-east-1"

Write-Host "Iniciando Glue Job: $jobName"

$jobRunId = aws glue start-job-run `
    --job-name $jobName `
    --region $region `
    --query "JobRunId" `
    --output text

if ($LASTEXITCODE -ne 0) {
    throw "Falha ao iniciar o Glue Job."
}

Write-Host "JobRunId: $jobRunId"

do {
    Start-Sleep -Seconds 15

    $status = aws glue get-job-run `
        --job-name $jobName `
        --run-id $jobRunId `
        --region $region `
        --query "JobRun.JobRunState" `
        --output text

    if ($LASTEXITCODE -ne 0) {
        throw "Falha ao consultar o status do Glue Job."
    }

    Write-Host "Status atual: $status"

} while ($status -in @("STARTING", "WAITING", "RUNNING", "STOPPING"))

if ($status -eq "SUCCEEDED") {
    Write-Host "Glue Job concluido com sucesso!"
} else {
    throw "Glue Job terminou com status: $status"
}
