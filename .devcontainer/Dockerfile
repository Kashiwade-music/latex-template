FROM texlive/texlive:latest

ARG TEX_UID=1000
RUN if [ "$TEX_UID" != "$(id -u texlive)" ]; then usermod --uid "$TEX_UID" texlive; fi
USER texlive
# Cache the font index once instead of scanning TeX Live on every Compose run.
RUN luaotfload-tool --update
WORKDIR /workspace
