$ErrorActionPreference = "Stop"

$database = "mercadofacil"
$workgroup = "primary"
$region = "us-east-1"
$output = "s3://mercadofacil-6325238-bigdata-2026/athena-results/"

$queries = @(
    @{
        Nome = "Receita por categoria"
        SQL = "SELECT * FROM receita_por_categoria ORDER BY category"
    },
    @{
        Nome = "Faturamento por produto"
        SQL = "SELECT * FROM faturamento_por_produto ORDER BY faturamento DESC LIMIT 10"
    }
)

foreach ($query in $queries) {
    Write-Host "`nConsulta: $($query.Nome)"

    $queryId = aws athena start-query-execution `
        --query-string $query.SQL `
        --query-execution-context "Database=$database" `
        --result-configuration "OutputLocation=$output" `
        --work-group $workgroup `
        --region $region `
        --query "QueryExecutionId" `
        --output text

    if ($LASTEXITCODE -ne 0) {
        throw "Falha ao iniciar consulta no Athena."
    }

    do {
        Start-Sleep -Seconds 2

        $status = aws athena get-query-execution `
            --query-execution-id $queryId `
            --region $region `
            --query "QueryExecution.Status.State" `
            --output text

        if ($LASTEXITCODE -ne 0) {
            throw "Falha ao consultar status do Athena."
        }

        Write-Host "Status: $status"
    } while ($status -in @("QUEUED", "RUNNING"))

    if ($status -ne "SUCCEEDED") {
        throw "Consulta falhou: $queryId"
    }

    Write-Host "Resultado:"
    aws athena get-query-results `
        --query-execution-id $queryId `
        --region $region

    if ($LASTEXITCODE -ne 0) {
        throw "Falha ao obter resultados."
    }
}
