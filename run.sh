
#!/usr/bin/env bash

set -euo pipefail

# Localiza a raiz do projeto.
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Converte o caminho para o formato Windows quando estiver no WSL.
if command -v wslpath >/dev/null 2>&1 && grep -qi microsoft /proc/version 2>/dev/null; then
    ROOT_DIR_WINDOWS="$(wslpath -w "$ROOT_DIR")"
else
    ROOT_DIR_WINDOWS="$ROOT_DIR"
fi

# Permite personalizar o comando Python.
PYTHON_BIN="${PYTHON:-python3}"

if [ "$#" -lt 1 ]; then
    echo "Uso: ./run.sh <estagio> --input <entrada> --output <saida>"
    exit 1
fi

ESTAGIO="$1"
shift

case "$ESTAGIO" in
    wordcount) SCRIPT="src/wordcount/wordcount.py" ;;
    stream) SCRIPT="src/stream/stream.py" ;;
    nosql) SCRIPT="src/nosql/nosql.py" ;;
    rdd) SCRIPT="src/rdd/rdd.py" ;;
    sql) SCRIPT="src/sql/sql.py" ;;
    ml) SCRIPT="src/ml/ml.py" ;;
    nlp) SCRIPT="src/nlp/nlp.py" ;;
    dw) SCRIPT="src/dw/dw.py" ;;
    viz) SCRIPT="src/viz/viz.py" ;;
    pipeline) SCRIPT="src/pipeline/pipeline.py" ;;
    api) SCRIPT="src/api/api.py" ;;
    *)
        echo "Estagio desconhecido: $ESTAGIO"
        echo "Estagios disponíveis:"
        echo "wordcount stream nosql rdd sql ml nlp dw viz pipeline api"
        exit 1
        ;;
esac

if [ ! -f "$ROOT_DIR/$SCRIPT" ]; then
    echo "Erro: script não encontrado: $SCRIPT"
    exit 1
fi

echo "Executando estágio: $ESTAGIO"

exec "$PYTHON_BIN" "$ROOT_DIR_WINDOWS/$SCRIPT" "$@"
