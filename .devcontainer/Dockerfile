# TeX Live 2026, 2026-12-20 (linux/amd64 and linux/arm64).
FROM texlive/texlive@sha256:24face11dc1c64a6e650356a90ea8624d28ebabd83c2d5d7e4f611816d204b68

ARG TEX_UID=1000
RUN if [ "$TEX_UID" != "$(id -u texlive)" ]; then usermod --uid "$TEX_UID" texlive; fi
USER texlive
# Cache the font index once instead of scanning TeX Live on every Compose run.
RUN luaotfload-tool --update
WORKDIR /workspace
