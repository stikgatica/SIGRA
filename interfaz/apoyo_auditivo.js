/**
 * Componente reutilizable de lectura auditiva inclusiva para SIGRA (Fase 2.1).
 *
 * Usa exclusivamente la Web Speech API nativa del navegador (sin servicios
 * externos, sin claves API y sin generar archivos de audio).
 * Se comparte entre la evaluación estudiantil y la sección docente
 * "Banco de preguntas y apoyos".
 */
(function (global) {
  "use strict";

  const VELOCIDAD_POR_DEFECTO = 0.9;
  const REGIONES_LATAM = new Set([
    "es-419", "es-mx", "es-ar", "es-co", "es-pe", "es-uy", "es-py",
    "es-bo", "es-ec", "es-ve", "es-cr", "es-pa", "es-do", "es-gt",
    "es-hn", "es-ni", "es-sv", "es-pr", "es-us"
  ]);
  const PALABRAS_VOZ_NATURAL = ["natural", "neural", "online", "google", "helena", "sabina", "paloma", "catalina", "lorenzo", "pablo", "paulina", "monica", "jorge"];
  const PALABRAS_VOZ_ROBOTICA = ["espeak", "mbrola", "festival", "compact"];

  let instanciaActiva = null;
  let velocidadGlobal = VELOCIDAD_POR_DEFECTO;

  function soportaSintesis() {
    return typeof global.speechSynthesis !== "undefined" && typeof global.SpeechSynthesisUtterance !== "undefined";
  }

  function puntuarVozEspanol(voz) {
    if (!voz || !voz.lang) return -1;
    const lang = String(voz.lang).toLowerCase().replace("_", "-");
    if (!lang.startsWith("es")) return -1;

    let puntaje = 0;
    // Prioridad 1: Español de Chile.
    if (lang === "es-cl") puntaje += 300;
    // Prioridad 2: Español latinoamericano.
    else if (REGIONES_LATAM.has(lang)) puntaje += 200;
    // Prioridad 3: Otras voces en español.
    else puntaje += 100;

    // Priorizar voces locales disponibles en el equipo (privacidad y ejecución offline).
    if (voz.localService) puntaje += 60;

    const nombre = String(voz.name || "").toLowerCase();
    if (PALABRAS_VOZ_NATURAL.some((p) => nombre.includes(p))) puntaje += 25;
    if (PALABRAS_VOZ_ROBOTICA.some((p) => nombre.includes(p))) puntaje -= 40;
    if (voz.default) puntaje += 5;
    return puntaje;
  }

  function seleccionarMejorVozLocal() {
    if (!soportaSintesis()) return null;
    const voces = global.speechSynthesis.getVoices() || [];
    const candidatas = voces
      .filter((v) => v && v.lang && String(v.lang).toLowerCase().startsWith("es"))
      .filter((v) => v.localService !== false);

    if (!candidatas.length) return null;
    candidatas.sort((a, b) => puntuarVozEspanol(b) - puntuarVozEspanol(a));
    return candidatas[0] || null;
  }

  function detenerTodo() {
    if (soportaSintesis()) {
      try {
        global.speechSynthesis.cancel();
      } catch (_e) {
        // Ignorar errores de cancelación en navegadores restringidos.
      }
    }
    if (instanciaActiva) {
      instanciaActiva.marcarDetenido();
      instanciaActiva = null;
    }
  }

  function crearControlAuditivo(contenedor, opciones) {
    const opts = opciones || {};
    const modoDocente = Boolean(opts.modoDocente);

    let textoActual = "";
    let estado = "detenido"; // "detenido" | "reproduciendo" | "pausado"
    let habilitado = false;
    let motivoRestriccion = "";

    contenedor.innerHTML = `
      <div class="barra-apoyo-auditivo oculto" role="group" aria-label="Controles de lectura auditiva">
        <button type="button" class="btn-audio-principal" aria-label="Escuchar enunciado" title="Escuchar enunciado">
          <span class="icono-altavoz" aria-hidden="true">🔊</span>
          <span class="txt-audio-principal">Escuchar</span>
        </button>
        <button type="button" class="btn-audio-sec btn-audio-detener oculto" aria-label="Detener lectura" title="Detener">Detener</button>
        <button type="button" class="btn-audio-sec btn-audio-repetir oculto" aria-label="Escuchar nuevamente" title="Escuchar nuevamente">Repetir</button>
        <label class="control-velocidad-audio oculto">
          <span class="sr-only">Velocidad de lectura</span>
          <select class="select-velocidad-audio" aria-label="Velocidad de lectura">
            <option value="0.75">0,75×</option>
            <option value="0.9" selected>0,9×</option>
            <option value="1">1,0×</option>
            <option value="1.15">1,15×</option>
          </select>
        </label>
        <span class="aviso-audio-discreto oculto" role="status" aria-live="polite"></span>
      </div>
    `;

    const barra = contenedor.querySelector(".barra-apoyo-auditivo");
    const btnPrincipal = contenedor.querySelector(".btn-audio-principal");
    const txtPrincipal = contenedor.querySelector(".txt-audio-principal");
    const btnDetener = contenedor.querySelector(".btn-audio-detener");
    const btnRepetir = contenedor.querySelector(".btn-audio-repetir");
    const wrapVel = contenedor.querySelector(".control-velocidad-audio");
    const selVel = contenedor.querySelector(".select-velocidad-audio");
    const aviso = contenedor.querySelector(".aviso-audio-discreto");

    if (selVel) {
      selVel.value = String(velocidadGlobal);
    }

    function actualizarUi() {
      if (!barra) return;
      if (!habilitado) {
        if (modoDocente && motivoRestriccion) {
          barra.classList.remove("oculto");
          btnPrincipal.classList.add("oculto");
          btnDetener.classList.add("oculto");
          btnRepetir.classList.add("oculto");
          wrapVel.classList.add("oculto");
          aviso.textContent = `Audio deshabilitado por pertinencia pedagógica: ${motivoRestriccion}`;
          aviso.classList.remove("oculto");
        } else {
          barra.classList.add("oculto");
        }
        return;
      }

      barra.classList.remove("oculto");
      btnPrincipal.classList.remove("oculto");
      wrapVel.classList.remove("oculto");

      if (estado === "reproduciendo") {
        txtPrincipal.textContent = "Pausar";
        btnPrincipal.setAttribute("aria-label", "Pausar lectura");
        btnDetener.classList.remove("oculto");
        btnRepetir.classList.remove("oculto");
      } else if (estado === "pausado") {
        txtPrincipal.textContent = "Reanudar";
        btnPrincipal.setAttribute("aria-label", "Reanudar lectura");
        btnDetener.classList.remove("oculto");
        btnRepetir.classList.remove("oculto");
      } else {
        txtPrincipal.textContent = "Escuchar";
        btnPrincipal.setAttribute("aria-label", "Escuchar enunciado");
        btnDetener.classList.add("oculto");
        btnRepetir.classList.add("oculto");
      }
    }

    function mostrarAvisoDiscreto(mensaje) {
      if (!aviso) return;
      aviso.textContent = mensaje;
      aviso.classList.remove("oculto");
    }

    function limpiarAviso() {
      if (!aviso) return;
      aviso.textContent = "";
      aviso.classList.add("oculto");
    }

    function marcarDetenido() {
      estado = "detenido";
      actualizarUi();
    }

    function iniciarLectura() {
      if (!habilitado || !textoActual) return;
      if (!soportaSintesis()) {
        mostrarAvisoDiscreto("Apoyo auditivo no disponible en este navegador.");
        return;
      }

      const voz = seleccionarMejorVozLocal();
      const vocesTotales = global.speechSynthesis.getVoices() || [];
      // Si el navegador ya cargó voces y ninguna es local en español, informamos discretamente.
      if (vocesTotales.length > 0 && !voz) {
        mostrarAvisoDiscreto("No hay una voz local en español disponible en este dispositivo.");
        return;
      }

      detenerTodo();
      limpiarAviso();

      const utter = new global.SpeechSynthesisUtterance(textoActual);
      utter.lang = voz ? voz.lang : "es-CL";
      if (voz) utter.voice = voz;
      utter.rate = velocidadGlobal;
      utter.pitch = 1.0;

      utter.onend = () => {
        if (instanciaActiva === api) {
          instanciaActiva = null;
        }
        marcarDetenido();
      };
      utter.onerror = () => {
        if (instanciaActiva === api) {
          instanciaActiva = null;
        }
        marcarDetenido();
      };

      instanciaActiva = api;
      estado = "reproduciendo";
      actualizarUi();
      global.speechSynthesis.speak(utter);
    }

    btnPrincipal.addEventListener("click", () => {
      if (!habilitado) return;
      if (estado === "reproduciendo" && soportaSintesis()) {
        global.speechSynthesis.pause();
        estado = "pausado";
        actualizarUi();
        return;
      }
      if (estado === "pausado" && soportaSintesis()) {
        global.speechSynthesis.resume();
        estado = "reproduciendo";
        actualizarUi();
        return;
      }
      iniciarLectura();
    });

    btnDetener.addEventListener("click", () => {
      detenerTodo();
    });

    btnRepetir.addEventListener("click", () => {
      iniciarLectura();
    });

    selVel.addEventListener("change", () => {
      const nueva = Number(selVel.value);
      if (!Number.isNaN(nueva) && nueva >= 0.5 && nueva <= 1.5) {
        velocidadGlobal = nueva;
        if (estado === "reproduciendo") {
          iniciarLectura();
        }
      }
    });

    const api = {
      configurar(datosAudio) {
        if (instanciaActiva === api) {
          detenerTodo();
        }
        limpiarAviso();
        estado = "detenido";
        if (!datosAudio || !datosAudio.habilitado || !datosAudio.texto_verbalizado) {
          habilitado = false;
          textoActual = "";
          motivoRestriccion = (datosAudio && datosAudio.motivo_restriccion) || "";
          actualizarUi();
          return;
        }
        habilitado = true;
        textoActual = String(datosAudio.texto_verbalizado);
        motivoRestriccion = "";
        if (selVel) selVel.value = String(velocidadGlobal);
        actualizarUi();
      },
      limpiar() {
        if (instanciaActiva === api) {
          detenerTodo();
        }
        habilitado = false;
        textoActual = "";
        motivoRestriccion = "";
        estado = "detenido";
        limpiarAviso();
        actualizarUi();
      },
      marcarDetenido,
    };

    return api;
  }

  // Asegura precarga de lista de voces en navegadores Chromium/Edge.
  if (soportaSintesis() && typeof global.speechSynthesis.getVoices === "function") {
    global.speechSynthesis.getVoices();
  }

  global.SigraApoyoAuditivo = {
    crearControlAuditivo: crearControlAuditivo,
    detenerTodo: detenerTodo,
    seleccionarMejorVozLocal: seleccionarMejorVozLocal,
    soportaSintesis: soportaSintesis,
  };
})(window);
