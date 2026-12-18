#!/usr/bin/env python3
"""Servidor de pruebas local de PC Game Archive, con HTTP Range para MP4.

Uso: python servidor_local.py [puerto] [--directory RUTA]
Solo escucha en 127.0.0.1. No es un servidor de producción.
"""
import argparse
import functools
import http.server
import os
from pathlib import Path
import re
import shutil


_RANGE = re.compile(r"bytes=(\d*)-(\d*)\Z", re.IGNORECASE | re.ASCII)


def intervalo(header, size):
    """(inicio, fin inclusive), None (ignorar) o False (no satisfacible)."""
    match = _RANGE.fullmatch(header.strip())
    if not match:
        # Rangos múltiples o sintaxis no soportada: responder con el archivo entero.
        return None
    start, end = match.groups()
    if not start and not end:
        return None
    if size == 0:
        return False
    if start:
        first = int(start)
        last = min(int(end), size - 1) if end else size - 1
        if first >= size or first > last:
            return False
        return first, last
    count = int(end)
    if count == 0:
        return False
    return max(0, size - count), size - 1


class LocalRangeHandler(http.server.SimpleHTTPRequestHandler):
    """Sirve MP4 por fragmentos; para el resto delega en el servidor estándar."""

    def send_head(self):
        self._remaining = None
        path = Path(self.translate_path(self.path))
        if path.suffix.lower() != ".mp4" or not path.is_file():
            return super().send_head()

        try:
            stream = path.open("rb")
        except OSError:
            self.send_error(404, "Archivo no encontrado")
            return None

        try:
            stat = os.fstat(stream.fileno())
            size = stat.st_size
            modified = self.date_time_string(stat.st_mtime)
            requested = self.headers.get("Range") if self.command == "GET" else None
            if_range = self.headers.get("If-Range")
            if if_range and if_range != modified:
                requested = None
            bounds = intervalo(requested, size) if requested else None
            if bounds is False:
                self.send_response(416)
                self.send_header("Accept-Ranges", "bytes")
                self.send_header("Content-Range", f"bytes */{size}")
                self.send_header("Content-Length", "0")
                self.end_headers()
                stream.close()
                return None

            if bounds is None:
                self.send_response(200)
                length = size
            else:
                start, end = bounds
                stream.seek(start)
                length = end - start + 1
                self._remaining = length
                self.send_response(206)
                self.send_header("Content-Range", f"bytes {start}-{end}/{size}")

            self.send_header("Content-Type", "video/mp4")
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Length", str(length))
            self.send_header("Last-Modified", modified)
            self.end_headers()
            return stream
        except BaseException:
            stream.close()
            raise

    def copyfile(self, source, outputfile):
        try:
            if self._remaining is None:
                shutil.copyfileobj(source, outputfile)
                return
            remaining = self._remaining
            while remaining:
                data = source.read(min(64 * 1024, remaining))
                if not data:
                    break
                outputfile.write(data)
                remaining -= len(data)
        except (BrokenPipeError, ConnectionResetError):
            # El navegador puede cancelar una petición al avanzar el vídeo.
            pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", type=int, nargs="?", default=8000)
    parser.add_argument("--directory", default=".", help="Directorio generado de la web")
    args = parser.parse_args()
    handler = functools.partial(LocalRangeHandler, directory=args.directory)
    with http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print(f"PC Game Archive: http://127.0.0.1:{server.server_port}/ (Ctrl+C para salir)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
