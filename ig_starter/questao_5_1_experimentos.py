"""Executa as 12 rodadas da Parte 5 (Reno)."""

from pathlib import Path
import subprocess
import sys


def main():
    pasta_base = Path(__file__).resolve().parent  # Pasta ig_starter
    perdas = ["0.02", "0.1", "0.5", "2"]  # Porcentagens de perda

    if not (pasta_base / "dumbbell.py").is_file():
        raise SystemExit("Coloque run_p5.py na mesma pasta de dumbbell.py.")

    for perda in perdas:  # Percorre as quatro porcentagens
        for rep in range(1, 4):  # Três repetições para cada perda

            pasta = Path(f"dados/p5/reno-loss{perda}/rep{rep}")
            destino = pasta_base / pasta

            # Não sobrescrever dados caso o programa seja retomado.
            if destino.exists():
                arquivos = ["metadata.json", "flow1.csv", "iperf_flow1.json"]
                if all((destino / a).is_file() and (destino / a).stat().st_size > 0
                       for a in arquivos):
                    print(f"Pasta já preenchida, pulando: {pasta}", flush=True)
                    continue
                raise SystemExit(f"Pasta incompleta: {pasta}. Confira antes de repetir.")

            print(f"Perda: {perda}% | Repetição: {rep}", flush=True)

            # Executa o experimento e espera terminar antes de iniciar o próximo.
            subprocess.run([
                sys.executable, "dumbbell.py",
                "--n", "1",
                "--cc", "reno",
                "--rtt-ms", "100",
                "--bw", "50",
                "--buffer", "2000",
                "--loss", perda,
                "--duration", "200",
                "--out", str(pasta)
            ], cwd=pasta_base, check=True)

    print("Parte 5: rodadas concluídas ou já existentes.", flush=True)


if __name__ == "__main__":
    main()
