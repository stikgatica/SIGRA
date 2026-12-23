/**
 * Componente reutilizable de segmentación de instrucciones (Fase 2.2).
 *
 * Presenta enunciados extensos por partes dentro del mismo espacio del enunciado
 * original, manteniendo visibles los segmentos anteriores, permitiendo avanzar,
 * retroceder, regresar al enunciado completo y leer en voz alta el segmento
 * activo mediante `SigraApoyoAuditivo` (sin crear otro motor de audio).
 */
(function (global) {
  "use strict";

  function esc(valor) {
    return String(valor == null ? "" : valor)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function crearControlSegmentacion(config) {
    const cfg = config || {};
    const contenedorBoton = cfg.contenedorBoton;
    const contenedorEnunciado = cfg.contenedorEnunciado;
    const formatearHtml = typeof cfg.formatearHtml === "function" ? cfg.formatearHtml : esc;
    const modoDocente = Boolean(cfg.modoDocente);

    let enunciadoOriginal = "";
    let datosSegmentacion = null;
    let modoPorPartes = false;
    let indiceActual = 0; // 0-indexed: se muestran segmentos 0..indiceActual

    function detenerAudioActivo() {
      if (global.SigraApoyoAuditivo && typeof global.SigraApoyoAuditivo.detenerTodo === "function") {
        global.SigraApoyoAuditivo.detenerTodo();
      }
    }

    function leerSegmentoActual() {
      if (!datosSegmentacion || !datosSegmentacion.segmentos) return;
      const seg = datosSegmentacion.segmentos[indiceActual];
      if (!seg || !seg.texto_verbalizado) return;
      if (!global.SigraApoyoAuditivo || !global.SigraApoyoAuditivo.soportaSintesis()) return;
      detenerAudioActivo();
      const voz = global.SigraApoyoAuditivo.seleccionarMejorVozLocal();
      const utter = new global.SpeechSynthesisUtterance(seg.texto_verbalizado);
      utter.lang = voz ? voz.lang : "es-CL";
      if (voz) utter.voice = voz;
      utter.rate = 0.9;
      utter.pitch = 1.0;
      global.speechSynthesis.speak(utter);
    }

    function renderizar() {
      if (!contenedorBoton || !contenedorEnunciado) return;

      if (!datosSegmentacion || !Array.isArray(datosSegmentacion.segmentos) || datosSegmentacion.segmentos.length < 2) {
        contenedorBoton.innerHTML = "";
        contenedorBoton.classList.add("oculto");
        return;
      }

      contenedorBoton.classList.remove("oculto");
      const textoBtn = modoPorPartes ? "Ver enunciado completo" : "Leer por partes";
      contenedorBoton.innerHTML = `
        <button type="button" class="btn-leer-partes" aria-expanded="${modoPorPartes ? "true" : "false"}">${esc(textoBtn)}</button>
      `;

      const btnToggle = contenedorBoton.querySelector(".btn-leer-partes");
      btnToggle.addEventListener("click", () => {
        detenerAudioActivo();
        modoPorPartes = !modoPorPartes;
        if (modoPorPartes) {
          indiceActual = 0;
        }
        renderizar();
      });

      if (!modoPorPartes) {
        contenedorEnunciado.innerHTML = formatearHtml(enunciadoOriginal);
        return;
      }

      const segs = datosSegmentacion.segmentos;
      const visibles = segs.slice(0, indiceActual + 1);
      const bloquesHtml = visibles
        .map((s, idx) => {
          const esActual = idx === indiceActual;
          return `
            <div class="segmento-item ${esActual ? "segmento-actual" : "segmento-previo"}">
              <span class="segmento-etiqueta">Parte ${idx + 1}: ${esc(s.etiqueta || "")}</span>
              <div class="segmento-texto">${formatearHtml(s.texto)}</div>
            </div>`;
        })
        .join("");

      const tieneAudio = Boolean(segs[indiceActual] && segs[indiceActual].texto_verbalizado);
      const btnEscucharSeg = tieneAudio
        ? `<button type="button" class="btn-audio-sec btn-seg-audio" aria-label="Escuchar esta parte">🔊 Escuchar esta parte</button>`
        : "";
      const notaDocente = modoDocente && datosSegmentacion.fundamentacion
        ? `<div class="meta" style="margin-top:0.45rem; font-size:0.78rem;"><strong>Criterio de segmentación:</strong> ${esc(datosSegmentacion.fundamentacion)}</div>`
        : "";

      contenedorEnunciado.innerHTML = `
        <div class="segmentacion-contenedor" role="region" aria-label="Enunciado por partes">
          ${bloquesHtml}
          <div class="segmentacion-controles">
            <button type="button" class="btn-audio-sec btn-seg-anterior" ${indiceActual <= 0 ? "disabled" : ""}>← Anterior</button>
            <span class="segmentacion-progreso">Parte ${indiceActual + 1} de ${segs.length}</span>
            <button type="button" class="btn-audio-sec btn-seg-siguiente" ${indiceActual >= segs.length - 1 ? "disabled" : ""}>Siguiente →</button>
            ${btnEscucharSeg}
          </div>
          ${notaDocente}
        </div>
      `;

      const btnAnt = contenedorEnunciado.querySelector(".btn-seg-anterior");
      const btnSig = contenedorEnunciado.querySelector(".btn-seg-siguiente");
      const btnAud = contenedorEnunciado.querySelector(".btn-seg-audio");

      if (btnAnt) {
        btnAnt.addEventListener("click", () => {
          if (indiceActual > 0) {
            detenerAudioActivo();
            indiceActual -= 1;
            renderizar();
          }
        });
      }
      if (btnSig) {
        btnSig.addEventListener("click", () => {
          if (indiceActual < segs.length - 1) {
            detenerAudioActivo();
            indiceActual += 1;
            renderizar();
          }
        });
      }
      if (btnAud) {
        btnAud.addEventListener("click", () => {
          leerSegmentoActual();
        });
      }
    }

    return {
      configurar(enunciado, segmentacion) {
        detenerAudioActivo();
        enunciadoOriginal = String(enunciado || "");
        datosSegmentacion = segmentacion || null;
        modoPorPartes = false;
        indiceActual = 0;
        renderizar();
      },
      limpiar() {
        detenerAudioActivo();
        enunciadoOriginal = "";
        datosSegmentacion = null;
        modoPorPartes = false;
        indiceActual = 0;
        if (contenedorBoton) {
          contenedorBoton.innerHTML = "";
          contenedorBoton.classList.add("oculto");
        }
      },
    };
  }

  global.SigraApoyoSegmentacion = {
    crearControlSegmentacion: crearControlSegmentacion,
  };
})(window);
