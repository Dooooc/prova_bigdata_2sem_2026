import argparse
import csv
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import unquote


def carregar_csv(caminho):
    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def carregar_dados(pasta):
    pasta = Path(pasta)

    receita = carregar_csv(
        pasta / "revenue_by_category.csv"
    )

    dashboard = carregar_csv(
        pasta / "dashboard_dataset.csv"
    )

    # Converte os campos numéricos para os tipos exigidos.
    for linha in dashboard:
        linha["rank"] = int(linha["rank"])

    with open(
        pasta / "pipeline_summary.json",
        "r",
        encoding="utf-8"
    ) as arquivo:
        resumo = json.load(arquivo)

    return receita, dashboard, resumo


def criar_servidor(pasta, porta):
    receita, dashboard, resumo = carregar_dados(pasta)

    class APIHandler(BaseHTTPRequestHandler):

        def enviar_json(self, dados, status=200):
            conteudo = json.dumps(
                dados,
                ensure_ascii=False
            ).encode("utf-8")

            self.send_response(status)
            self.send_header(
                "Content-Type",
                "application/json; charset=utf-8"
            )
            self.send_header(
                "Content-Length",
                str(len(conteudo))
            )
            self.end_headers()
            self.wfile.write(conteudo)

        def do_GET(self):
            caminho = unquote(self.path)

            if caminho == "/health":
                self.enviar_json({"status": "ok"})

            elif caminho == "/receita-por-categoria":
                resultado = [
                    {
                        "category": item["category"],
                        "revenue": f'{float(item["revenue"]):.2f}'
                    }
                    for item in sorted(
                        receita,
                        key=lambda item: item["category"]
                    )
                ]

                self.enviar_json(resultado)

            elif caminho.startswith("/receita-por-categoria/"):
                categoria = caminho.split(
                    "/receita-por-categoria/",
                    1
                )[1]

                resultado = next(
                    (
                        item for item in receita
                        if item["category"] == categoria
                    ),
                    None
                )

                if resultado is None:
                    self.enviar_json(
                        {"erro": "Categoria não encontrada"},
                        404
                    )
                else:
                    self.enviar_json({
                        "category": resultado["category"],
                        "revenue": f'{float(resultado["revenue"]):.2f}'
                    })

            elif caminho == "/top-categorias":
                resultado = [
                    {
                        "category": item["category"],
                        "revenue": f'{float(item["revenue"]):.2f}',
                        "rank": int(item["rank"]),
                        "pct_share": f'{float(item["pct_share"]):.2f}'
                    }
                    for item in sorted(
                        dashboard,
                        key=lambda item: int(item["rank"])
                    )
                ]

                self.enviar_json(resultado)

            elif caminho == "/resumo":
                self.enviar_json(resumo)

            else:
                self.enviar_json(
                    {"erro": "Endpoint não encontrado"},
                    404
                )

        def log_message(self, formato, *args):
            print(
                f"{self.address_string()} - {formato % args}"
            )

    servidor = HTTPServer(
        ("0.0.0.0", porta),
        APIHandler
    )

    print(f"API disponível na porta {porta}")
    print("Acesse http://localhost:{}/health".format(porta))

    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nEncerrando API...")
    finally:
        servidor.server_close()


def main():
    parser = argparse.ArgumentParser(
        description="API de consulta dos resultados de Big Data"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--port", type=int, default=8000)

    argumentos = parser.parse_args()

    arquivos = [
        "revenue_by_category.csv",
        "dashboard_dataset.csv",
        "pipeline_summary.json"
    ]

    for nome in arquivos:
        if not (argumentos.input / nome).is_file():
            raise FileNotFoundError(
                f"Arquivo obrigatório não encontrado: {nome}"
            )

    criar_servidor(argumentos.input, argumentos.port)


if __name__ == "__main__":
    main()