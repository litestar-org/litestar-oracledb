# Configuration file for the Sphinx documentation builder.
from __future__ import annotations

import os

from litestar_oracledb.__metadata__ import __project__ as project
from litestar_oracledb.__metadata__ import __version__ as version

# -- Environmental Data ------------------------------------------------------


# -- Project information -----------------------------------------------------
project = project  # noqa: PLW0127
author = "Cody Fincher"
release = version
release = os.getenv("_LITESTAR-ORACLEDB_DOCS_BUILD_VERSION", version.rsplit(".")[0])
copyright = "2024, Cody Fincher"  # noqa: A001

# -- General configuration ---------------------------------------------------
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.autosectionlabel",
    "sphinx.ext.githubpages",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
    "docs.fix_missing_references",
    "sphinx_copybutton",
    "sphinx.ext.todo",
    "sphinx_click",
    "sphinx_design",
]

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "oracledb": ("https://python-oracledb.readthedocs.io/en/latest/", None),
    "litestar": ("https://docs.litestar.dev/latest/", None),
}
PY_CLASS = "py:class"
PY_RE = r"py:.*"
PY_METH = "py:meth"
PY_ATTR = "py:attr"
PY_OBJ = "py:obj"

nitpicky = True
nitpick_ignore = [
    # external library / undocumented external
    (PY_CLASS, "ExternalType"),
    (PY_CLASS, "TypeEngine"),
    (PY_CLASS, "UserDefinedType"),
    (PY_METH, "type_engine"),
    # type vars and aliases / intentionally undocumented
    (PY_CLASS, "CollectionT"),
    (PY_CLASS, "EmptyType"),
    (PY_CLASS, "ModelT"),
    (PY_CLASS, "T"),
]
nitpick_ignore_regex = [
    (PY_RE, r"litestar_oracledb.*\.T"),
]

napoleon_google_docstring = True
napoleon_include_special_with_doc = True
napoleon_use_admonition_for_examples = True
napoleon_use_admonition_for_notes = True
napoleon_use_admonition_for_references = False
napoleon_attr_annotations = True

autoclass_content = "class"
autodoc_class_signature = "separated"
autodoc_default_options = {"special-members": "__init__", "show-inheritance": True, "members": True}
autodoc_member_order = "bysource"
autodoc_typehints_format = "short"
autodoc_type_aliases: dict[str, str] = {}

autosectionlabel_prefix_document = True

todo_include_todos = True

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# -- Style configuration -----------------------------------------------------
html_theme = "shibuya"
html_title = "Litestar OracleDB"
html_short_title = project
html_show_sourcelink = True
html_context = {
    "source_type": "github",
    "source_user": "litestar-org",
    "source_repo": "litestar-oracledb",
    "current_version": "latest",
    "version": release,
}

html_theme_options = {
    "accent_color": "amber",
    "github_url": "https://github.com/litestar-org/litestar-oracledb",
    "navigation_with_keys": True,
    "globaltoc_expand_depth": 1,
    "nav_links": [
        {"title": "Usage", "url": "usage/index"},
        {"title": "Reference", "url": "reference/index"},
    ],
}
