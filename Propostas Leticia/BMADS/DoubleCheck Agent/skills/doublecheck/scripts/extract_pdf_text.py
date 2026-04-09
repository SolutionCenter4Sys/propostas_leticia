#!/usr/bin/env python3
"""
Extrai texto de um PDF para análise pelo DoubleCheck.
Uso: python extract_pdf_text.py <caminho_para_arquivo.pdf>
Requer: pip install pypdf
"""
import sys

def extract_with_pypdf(path: str) -> str:
    try:
        from pypdf import PdfReader
    except ImportError:
        return "[ERRO] Instale pypdf: pip install pypdf"
    try:
        reader = PdfReader(path)
        parts = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                parts.append(f"--- Página {i + 1} ---\n{text}")
        raw = "\n\n".join(parts) if parts else "[AVISO] Nenhum texto extraído (PDF pode ser imagem/escaneado)."
        # Remove caracteres Unicode problemáticos para Windows/console
        return raw.replace("\u200b", "").replace("\u200c", "").replace("\u200d", "").replace("\ufeff", "")
    except Exception as e:
        return f"[ERRO] {type(e).__name__}: {e}"

def main():
    if len(sys.argv) < 2:
        print("Uso: python extract_pdf_text.py <caminho_para_arquivo.pdf> [ficheiro_saida.txt]", file=sys.stderr)
        sys.exit(1)
    path = sys.argv[1]
    out_path = sys.argv[2] if len(sys.argv) > 2 else None
    text = extract_with_pypdf(path)
    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        print(text, flush=True)

if __name__ == "__main__":
    main()
