"""Entry point for the packaged Windows app."""
from studio.windows import main
import sys

if __name__ == "__main__":
    main(verify="--offline-check" in sys.argv)
