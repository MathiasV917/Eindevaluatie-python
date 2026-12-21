from data_layer.database import init_db
from ui_layer.cli import start_cli


def main() -> None:
    init_db()
    start_cli()


if __name__ == "__main__":
    main()
