# Reglas de alcance y seguridad

**English:** [English version](REGLAS.md)

1. **Alcance autorizado:** solo `127.0.0.1:8080–8085` cuando el laboratorio elegido los requiera, los servicios de ese perfil Compose y los ficheros sintéticos del repositorio. Las APIs del rango DMZ no publican puertos del host y solo se alcanzan a través del gateway documentado. Nunca pruebes una IP, dominio, red, dispositivo Bluetooth o cuenta ajena.
2. No uses técnicas de evasión, persistencia, espionaje, robo de credenciales, exfiltración ni malware. Aquí se estudian señales, prevención, detección y respuesta mediante simulaciones.
3. Las cadenas `DEMO-*`, los usuarios y los eventos son ficticios. No introduzcas secretos, datos personales ni muestras reales.
4. No añadas contenedores privilegiados, red del host, socket Docker, montajes del sistema anfitrión o puertos expuestos a `0.0.0.0`.
5. Para redes y Bluetooth se usan PCAP, eventos o transcripciones sintéticas. Compose no recibe acceso a adaptadores físicos.
6. Detén el ejercicio si aparece tráfico fuera del objetivo local, datos reales o un servicio que no reconoces. Guarda la evidencia sintética, detén Compose y revisa el alcance.
7. El laboratorio no constituye autorización para evaluar sistemas de terceros. En el trabajo real, obtén permiso escrito, alcance, ventana, contactos de emergencia y reglas de parada.
8. No se incluyen ransomware ejecutable, spyware, robo/exfiltración de datos, persistencia, evasión ni automatización de movimiento lateral. Esos temas se cubren desde prevención, análisis inocuo, detección, respuesta y ejercicios tabletop.
9. Cada laboratorio dentro de `../red/`, `../blue/` o `../purple/` tiene una carpeta `surrender/` con spoilers didácticos. No copies valores ficticios a sistemas reales ni introduzcas datos reales en el laboratorio.

## Verificación rápida

```powershell
docker compose config
docker compose ps
```

Comprueba que solo se publican los puertos necesarios del perfil elegido, siempre en loopback (`127.0.0.1`), y que no se han añadido capacidades ni montajes del host. Las redes `dmz` y `application` del rango nuevo son internas; el gateway es el único componente multi-homed y las APIs quedan privadas. El aislamiento de Docker reduce exposición, pero no sustituye una VM dedicada cuando se experimenta con software de riesgo. No hay muestras de malware para ejecutar.
