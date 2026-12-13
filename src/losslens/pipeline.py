"""Run all LossLens stages end to end: python -m losslens.pipeline"""

from losslens import clean, energy_audit, explain, features, ingest, score, synth_hierarchy, train

STAGES = [ingest, clean, synth_hierarchy, energy_audit, features, train, score, explain]


def main():
    for stage in STAGES:
        print(f"Running {stage.__name__} ...")
        stage.run()
    print("Done. Output tables are in data/output/")


if __name__ == "__main__":
    main()
