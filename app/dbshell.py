import subprocess
import sys
from os.path import abspath, dirname

sys.path.insert(0, dirname(dirname(abspath(__file__))))

from app.core.config import settings

dsn = settings.platform_dsn

if dsn.startswith("postgres"):
    dsn = dsn.split("://", maxsplit=1)[-1]
    dsn = dsn.replace("ssl=", "sslmode=")
    subprocess.run(["psql", f"postgresql://{dsn}"])
else:
    raise NotImplementedError(f"{dsn=} is not supported")
