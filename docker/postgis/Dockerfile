ARG POSTGRES_VERSION
ARG POSTGIS_VERSION

FROM postgis/postgis:${POSTGRES_VERSION}-${POSTGIS_VERSION}-alpine
LABEL maintainer="soporte@kan.com.ar"

COPY ./initdb-geonode.sh /docker-entrypoint-initdb.d/geonode.sh
RUN chmod +x /docker-entrypoint-initdb.d/geonode.sh