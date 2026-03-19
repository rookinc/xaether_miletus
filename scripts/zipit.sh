#! /data/data/com.termux/files/usr/bin/bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MANUSCRIPT_DIR="${ROOT_DIR}/manuscript"
EXPORT_DIR="${ROOT_DIR}/export"
BASE_NAME="thalean-paper"
EXT="zip"

mkdir -p "${EXPORT_DIR}"

if [ ! -d "${MANUSCRIPT_DIR}" ]; then
  echo "Error: manuscript directory not found: ${MANUSCRIPT_DIR}" >&2
  exit 1
fi

next_zip_path() {
  local n=1
  local candidate
  while true; do
    candidate="${EXPORT_DIR}/${BASE_NAME}_${n}.${EXT}"
    if [ ! -e "${candidate}" ]; then
      printf '%s\n' "${candidate}"
      return 0
    fi
    n=$((n + 1))
  done
}

ZIP_PATH="$(next_zip_path)"

(
  cd "${ROOT_DIR}"
  zip -r "${ZIP_PATH}" manuscript \
    -x "manuscript/.git/*" \
    -x "manuscript/*.aux" \
    -x "manuscript/*.bbl" \
    -x "manuscript/*.blg" \
    -x "manuscript/*.fdb_latexmk" \
    -x "manuscript/*.fls" \
    -x "manuscript/*.log" \
    -x "manuscript/*.out" \
    -x "manuscript/*.synctex.gz" \
    -x "manuscript/*.toc"
)

echo "Created: ${ZIP_PATH}"
ls -lh "${ZIP_PATH}"
ls export
