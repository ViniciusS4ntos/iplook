import argparse
import socket
import sys
from urllib.parse import urlparse


def extrair_host(alvo: str) -> str:
    alvo = alvo.strip()
    if "://" in alvo:
        parsed = urlparse(alvo)
        return parsed.hostname or alvo
    return alvo.split("/")[0].split(":")[0]


def main() -> None:
    parser = argparse.ArgumentParser(prog="iplook", add_help=True)
    parser.add_argument("-u", "--url", required=True, help="URL ou dominio para resolver o IP")
    args = parser.parse_args()

    host = extrair_host(args.url)

    try:
        infos = socket.getaddrinfo(host, None)
        ips = []
        for item in infos:
            ip = item[4][0]
            if ip not in ips:
                ips.append(ip)

        print(f"Alvo: {host}")
        for ip in ips:
            print(ip)
    except socket.gaierror:
        print(f"Erro: nao foi possivel resolver '{host}'", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()