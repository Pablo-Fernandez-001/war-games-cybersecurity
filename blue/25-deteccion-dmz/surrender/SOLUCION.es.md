# Surrender — B25: Detección en DMZ

**English:** [English version](SOLUCION.md)

Ejecuta la matriz fija y correlaciona los eventos gateway/API por `trace_id`. Para `dmz-cross-owner`, la práctica registra 200 y la referencia 403; `dmz-owner` permanece 200 en ambas. Distingue el estado observado del riesgo: la práctica autoriza una identidad cruzada. Los eventos registran identidad sintética, estado y traza, no el cuerpo del registro. Las APIs no tienen publicación al host.
