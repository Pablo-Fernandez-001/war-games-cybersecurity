**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — P25: Purple DMZ validation

The full matrix returns practice/reference: health `200/200`, owner `200/200`, cross-owner `200/403`, anonymous `200/403`. Correlate logs by `trace_id`; Blue should alert on cross-owner 200, and Red must stay within fixed loopback targets. The API fix must require owner identity; positive and negative retests confirm legitimate reads still work.
