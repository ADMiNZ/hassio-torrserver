ARG BUILD_FROM
FROM ${BUILD_FROM}
ARG BUILD_ARCH
ENV TS_CONF_PATH="/config" TS_TORR_DIR="/config/torrents"
COPY checksums.txt /tmp/checksums.txt
RUN set -eu; case "$BUILD_ARCH" in amd64) arch=amd64;; aarch64) arch=arm64;; *) exit 1;; esac; \
    curl -fsSL "https://github.com/ADMiNZ/TorrServer/releases/download/MatriX.152.VME.HA.1/TorrServer-linux-${arch}" -o "/tmp/TorrServer-linux-${arch}"; \
    cd /tmp; grep "  TorrServer-linux-${arch}$" checksums.txt | sha256sum -c -; \
    mv "TorrServer-linux-${arch}" /usr/bin/torrserver; chmod 755 /usr/bin/torrserver; rm checksums.txt
COPY .build/rootfs/ /
RUN chmod 755 /run.sh
CMD ["/run.sh"]
