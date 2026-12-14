ARG GEOSERVER_VERSION
FROM docker.io/geonode/geoserver:${GEOSERVER_VERSION}-latest

COPY geoserver-${GEOSERVER_VERSION}-vectortiles-plugin/*.jar /usr/local/tomcat/webapps/geoserver/WEB-INF/lib/
