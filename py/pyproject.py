import os
import re
import tomllib

_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
_FILE_PY_PROJECT = os.path.join(_THIS_DIR, '..', 'pyproject.toml')


def read_pyproject():
  """Reads the pyproject.toml file using stdlib tomllib."""
  with open(_FILE_PY_PROJECT, "rb") as f:
    return tomllib.load(f)


_DATA = read_pyproject()

VERSION: str = _DATA.get('project', {}).get('version', '0.0.0')
NAME: str = _DATA.get('project', {}).get('name', 'rgthree-comfy-offline')
LOGO_URL: str = _DATA.get('tool', {}).get('comfy', {}).get('Icon', '')

LOGO_SVG = None


def _local_logo_svg():
  """The logo bundled with this repository (offline-safe, zero network calls)."""
  try:
    path = os.path.join(_THIS_DIR, '..', 'web', 'common', 'media', 'rgthree.svg')
    with open(path, 'r', encoding='utf-8') as f:
      svg = f.read()
    svg = re.sub(r'(id="bg".*fill=)"[^"]+"', r'\1"{bg}"', svg)
    svg = re.sub(r'(id="fg".*fill=)"[^"]+"', r'\1"{fg}"', svg)
    return svg
  except Exception:
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"></svg>'


async def get_logo_svg():
  """Always return the bundled local SVG without outbound network requests."""
  global LOGO_SVG
  if LOGO_SVG is None:
    LOGO_SVG = _local_logo_svg()
  return LOGO_SVG
