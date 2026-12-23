/**
 * Componentes reutilizables de modalidades alternativas de respuesta (Fase 2.3).
 *
 * Sincronizan la respuesta construida/seleccionada/ordenada con el campo
 * original `#input-respuesta` SIN enviar nunca automáticamente.
 * Se comparten entre la evaluación estudiantil y la vista previa docente.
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

  function crearControlModalidades(config) {
    const cfg = config || {};
    const contenedor = cfg.contenedor;
    const inputDestino = cfg.inputDestino;
    const modoDocente = Boolean(cfg.modoDocente);

    let datos = null;
    let abierto = false;
    let indiceModalidad = 0;

    function escribirRespuesta(valor) {
      if (!inputDestino) return;
      inputDestino.value = String(valor);
      inputDestino.dispatchEvent(new Event("input", { bubbles: true }));
    }

    function renderTeclado(mod, cuerpo) {
      const extras = Array.isArray(mod.teclas_extra) ? mod.teclas_extra : [];
      const digitos = ["7", "8", "9", "4", "5", "6", "1", "2", "3", "0"];
      const botonesDig = digitos
        .map((d) => `<button type="button" class="btn-tecla-math" data-tecla="${esc(d)}">${esc(d)}</button>`)
        .join("");
      const botonesExtra = extras
        .map((t) => `<button type="button" class="btn-tecla-math tecla-extra" data-tecla="${esc(t)}">${esc(t === " " ? "Espacio" : t)}</button>`)
        .join("");

      cuerpo.innerHTML = `
        <div class="teclado-math-grid" role="group" aria-label="Teclado matemático digital">
          <div class="teclado-math-digitos">${botonesDig}</div>
          <div class="teclado-math-extras">
            ${botonesExtra}
            <button type="button" class="btn-tecla-math tecla-accion" data-accion="borrar" aria-label="Borrar último carácter">⌫ Borrar</button>
            <button type="button" class="btn-tecla-math tecla-accion" data-accion="limpiar" aria-label="Limpiar respuesta">Limpiar</button>
          </div>
        </div>
      `;

      cuerpo.querySelectorAll("button").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (!inputDestino) return;
          const accion = btn.dataset.accion;
          if (accion === "borrar") {
            escribirRespuesta(inputDestino.value.slice(0, -1));
            return;
          }
          if (accion === "limpiar") {
            escribirRespuesta("");
            return;
          }
          escribirRespuesta(inputDestino.value + (btn.dataset.tecla || ""));
        });
      });
    }

    function renderSeleccion(mod, cuerpo) {
      const opciones = mod.opciones || [];
      const valorActual = inputDestino ? inputDestino.value.trim().toLowerCase() : "";
      const cards = opciones
        .map((op) => {
          const sel = valorActual && valorActual === String(op.valor).trim().toLowerCase();
          const sub = op.sub ? `<span class="opcion-sel-sub">${esc(op.sub)}</span>` : "";
          return `
            <button type="button" class="btn-opcion-sel ${sel ? "seleccionada" : ""}" data-valor="${esc(op.valor)}" aria-pressed="${sel ? "true" : "false"}">
              <strong>${esc(op.etiqueta)}</strong>
              ${sub}
            </button>`;
        })
        .join("");

      cuerpo.innerHTML = `<div class="seleccion-opciones-grid" role="group" aria-label="Opciones de respuesta">${cards}</div>`;
      cuerpo.querySelectorAll(".btn-opcion-sel").forEach((btn) => {
        btn.addEventListener("click", () => {
          escribirRespuesta(btn.dataset.valor || "");
          renderSeleccion(mod, cuerpo);
        });
      });
    }

    function renderConstruccion(mod, cuerpo) {
      const subtipo = mod.subtipo || "fichas_marco_diez";

      if (subtipo === "fichas_marco_diez") {
        const maximo = Number(mod.maximo || 10);
        let cantidad = 0;

        function pintarFichas() {
          const casillas = Array.from({ length: maximo }, (_, i) => {
            const llena = i < cantidad;
            return `<span class="celda-marco-resp ${llena ? "llena" : ""}" aria-hidden="true">${llena ? "●" : ""}</span>`;
          }).join("");

          cuerpo.innerHTML = `
            <div class="construccion-wrap">
              <div class="marco-diez-resp">${casillas}</div>
              <div class="construccion-controles">
                <button type="button" class="btn-audio-sec btn-quitar-ficha" ${cantidad <= 0 ? "disabled" : ""}>− Quitar ficha</button>
                <span class="construccion-valor">Fichas: <strong>${cantidad}</strong></span>
                <button type="button" class="btn-audio-sec btn-agregar-ficha" ${cantidad >= maximo ? "disabled" : ""}>+ Agregar ficha</button>
                <button type="button" class="btn-audio-sec btn-limpiar-const">Limpiar</button>
              </div>
            </div>
          `;
          cuerpo.querySelector(".btn-agregar-ficha").addEventListener("click", () => {
            if (cantidad < maximo) {
              cantidad += 1;
              escribirRespuesta(String(cantidad));
              pintarFichas();
            }
          });
          cuerpo.querySelector(".btn-quitar-ficha").addEventListener("click", () => {
            if (cantidad > 0) {
              cantidad -= 1;
              escribirRespuesta(String(cantidad));
              pintarFichas();
            }
          });
          cuerpo.querySelector(".btn-limpiar-const").addEventListener("click", () => {
            cantidad = 0;
            escribirRespuesta("");
            pintarFichas();
          });
        }
        pintarFichas();
        return;
      }

      if (subtipo === "bloques_du") {
        const maxD = Number(mod.max_decenas || 9);
        const maxU = Number(mod.max_unidades || 9);
        let decenas = 0;
        let unidades = 0;

        function pintarBloques() {
          const total = decenas * 10 + unidades;
          const barras = Array.from({ length: decenas }, () => `<span class="barra-decena-resp" aria-hidden="true"></span>`).join("");
          const cubos = Array.from({ length: unidades }, () => `<span class="cubo-unidad-resp" aria-hidden="true"></span>`).join("");
          cuerpo.innerHTML = `
            <div class="construccion-wrap">
              <div class="bloques-du-zona">
                <div class="bloques-du-col">
                  <span class="apoyo-etiqueta-du">Decenas (${decenas})</span>
                  <div class="bloques-du-lienzo">${barras || '<span class="meta">0</span>'}</div>
                  <div class="construccion-controles">
                    <button type="button" class="btn-audio-sec btn-d-menos" ${decenas <= 0 ? "disabled" : ""}>− 10</button>
                    <button type="button" class="btn-audio-sec btn-d-mas" ${decenas >= maxD ? "disabled" : ""}>+ 10</button>
                  </div>
                </div>
                <div class="bloques-du-col">
                  <span class="apoyo-etiqueta-du">Unidades (${unidades})</span>
                  <div class="bloques-du-lienzo">${cubos || '<span class="meta">0</span>'}</div>
                  <div class="construccion-controles">
                    <button type="button" class="btn-audio-sec btn-u-menos" ${unidades <= 0 ? "disabled" : ""}>− 1</button>
                    <button type="button" class="btn-audio-sec btn-u-mas" ${unidades >= maxU ? "disabled" : ""}>+ 1</button>
                  </div>
                </div>
              </div>
              <div class="construccion-controles">
                <span class="construccion-valor">Cantidad construida: <strong>${total}</strong></span>
                <button type="button" class="btn-audio-sec btn-du-limpiar">Limpiar</button>
              </div>
            </div>
          `;
          cuerpo.querySelector(".btn-d-mas").addEventListener("click", () => {
            if (decenas < maxD) { decenas += 1; escribirRespuesta(String(decenas * 10 + unidades)); pintarBloques(); }
          });
          cuerpo.querySelector(".btn-d-menos").addEventListener("click", () => {
            if (decenas > 0) { decenas -= 1; escribirRespuesta(String(decenas * 10 + unidades)); pintarBloques(); }
          });
          cuerpo.querySelector(".btn-u-mas").addEventListener("click", () => {
            if (unidades < maxU) { unidades += 1; escribirRespuesta(String(decenas * 10 + unidades)); pintarBloques(); }
          });
          cuerpo.querySelector(".btn-u-menos").addEventListener("click", () => {
            if (unidades > 0) { unidades -= 1; escribirRespuesta(String(decenas * 10 + unidades)); pintarBloques(); }
          });
          cuerpo.querySelector(".btn-du-limpiar").addEventListener("click", () => {
            decenas = 0; unidades = 0; escribirRespuesta(""); pintarBloques();
          });
        }
        pintarBloques();
        return;
      }

      if (subtipo === "barra_fraccion") {
        const minP = Number(mod.min_partes || 2);
        const maxP = Number(mod.max_partes || 10);
        let partes = 2;
        let pintadas = 0;

        function pintarFraccion() {
          const celdas = Array.from({ length: partes }, (_, i) => {
            const activa = i < pintadas;
            return `<button type="button" class="celda-frac-resp ${activa ? "pintada" : ""}" data-idx="${i}" aria-label="Parte ${i + 1} de ${partes}"></button>`;
          }).join("");

          cuerpo.innerHTML = `
            <div class="construccion-wrap">
              <div class="construccion-controles">
                <span>Partes iguales:</span>
                <button type="button" class="btn-audio-sec btn-p-menos" ${partes <= minP ? "disabled" : ""}>−</button>
                <strong>${partes}</strong>
                <button type="button" class="btn-audio-sec btn-p-mas" ${partes >= maxP ? "disabled" : ""}>+</button>
              </div>
              <div class="barra-frac-resp" role="group" aria-label="Barra fraccionaria construible">${celdas}</div>
              <div class="construccion-controles">
                <span class="construccion-valor">Fracción construida: <strong>${pintadas}/${partes}</strong></span>
                <button type="button" class="btn-audio-sec btn-f-limpiar">Limpiar</button>
              </div>
            </div>
          `;
          cuerpo.querySelector(".btn-p-menos").addEventListener("click", () => {
            if (partes > minP) {
              partes -= 1;
              pintadas = Math.min(pintadas, partes);
              escribirRespuesta(pintadas > 0 ? `${pintadas}/${partes}` : "");
              pintarFraccion();
            }
          });
          cuerpo.querySelector(".btn-p-mas").addEventListener("click", () => {
            if (partes < maxP) {
              partes += 1;
              escribirRespuesta(pintadas > 0 ? `${pintadas}/${partes}` : "");
              pintarFraccion();
            }
          });
          cuerpo.querySelectorAll(".celda-frac-resp").forEach((btn) => {
            btn.addEventListener("click", () => {
              const idx = Number(btn.dataset.idx);
              pintadas = idx + 1 === pintadas ? idx : idx + 1;
              escribirRespuesta(pintadas > 0 ? `${pintadas}/${partes}` : "");
              pintarFraccion();
            });
          });
          cuerpo.querySelector(".btn-f-limpiar").addEventListener("click", () => {
            pintadas = 0;
            escribirRespuesta("");
            pintarFraccion();
          });
        }
        pintarFraccion();
      }
    }

    function renderOrdenamiento(mod, cuerpo) {
      const lista = Array.from(mod.elementos || []);
      const modoSalida = mod.modo_salida || "primero";

      function calcularSalida() {
        if (!lista.length) return "";
        if (modoSalida === "extremos") {
          return `${lista[0]} y ${lista[lista.length - 1]}`;
        }
        if (modoSalida === "centro") {
          return String(lista[Math.floor(lista.length / 2)]);
        }
        return String(lista[0]);
      }

      function pintarLista() {
        const tarjetas = lista
          .map((el, idx) => `
            <div class="orden-tarjeta">
              <span class="orden-valor">${esc(el)}</span>
              <div class="orden-botones">
                <button type="button" class="btn-orden-mover" data-idx="${idx}" data-dir="-1" ${idx === 0 ? "disabled" : ""} aria-label="Mover ${esc(el)} a la izquierda">←</button>
                <button type="button" class="btn-orden-mover" data-idx="${idx}" data-dir="1" ${idx === lista.length - 1 ? "disabled" : ""} aria-label="Mover ${esc(el)} a la derecha">→</button>
              </div>
            </div>`)
          .join("");

        cuerpo.innerHTML = `
          <div class="construccion-wrap">
            <p class="meta" style="margin:0 0 0.45rem; font-size:0.82rem;">${esc(mod.indicacion || "Ordena los elementos con ← y →.")}</p>
            <div class="orden-lista" role="list">${tarjetas}</div>
            <div class="construccion-controles">
              <button type="button" class="btn-audio-principal btn-usar-orden">Usar este orden en mi respuesta</button>
            </div>
          </div>
        `;
        cuerpo.querySelectorAll(".btn-orden-mover").forEach((btn) => {
          btn.addEventListener("click", () => {
            const idx = Number(btn.dataset.idx);
            const dir = Number(btn.dataset.dir);
            const destino = idx + dir;
            if (destino < 0 || destino >= lista.length) return;
            const tmp = lista[idx];
            lista[idx] = lista[destino];
            lista[destino] = tmp;
            pintarLista();
          });
        });
        cuerpo.querySelector(".btn-usar-orden").addEventListener("click", () => {
          escribirRespuesta(calcularSalida());
        });
      }
      pintarLista();
    }

    function renderizar() {
      if (!contenedor) return;
      if (!datos || !Array.isArray(datos.modalidades) || !datos.modalidades.length) {
        contenedor.innerHTML = "";
        contenedor.classList.add("oculto");
        return;
      }

      contenedor.classList.remove("oculto");
      const mods = datos.modalidades;
      if (indiceModalidad >= mods.length) indiceModalidad = 0;

      const tabsHtml =
        abierto && mods.length > 1
          ? `<div class="modalidades-tabs" role="tablist">${mods
              .map(
                (m, idx) =>
                  `<button type="button" role="tab" class="btn-modalidad-tab ${idx === indiceModalidad ? "activo" : ""}" data-idx="${idx}" aria-selected="${idx === indiceModalidad ? "true" : "false"}">${esc(m.etiqueta || m.tipo)}</button>`
              )
              .join("")}</div>`
          : "";

      const notaDocente =
        modoDocente && abierto && datos.fundamentacion
          ? `<p class="meta" style="margin:0.45rem 0 0; font-size:0.78rem;"><strong>Pertinencia:</strong> ${esc(datos.fundamentacion)}</p>`
          : "";

      contenedor.innerHTML = `
        <div class="bloque-otra-forma">
          <button type="button" class="btn-otra-forma" aria-expanded="${abierto ? "true" : "false"}">
            ${abierto ? "Ocultar otra forma de responder" : "Otra forma de responder"}
          </button>
          <div class="panel-otra-forma ${abierto ? "" : "oculto"}">
            ${tabsHtml}
            <div class="cuerpo-modalidad"></div>
            ${notaDocente}
          </div>
        </div>
      `;

      contenedor.querySelector(".btn-otra-forma").addEventListener("click", () => {
        abierto = !abierto;
        renderizar();
      });

      if (!abierto) return;

      contenedor.querySelectorAll(".btn-modalidad-tab").forEach((tab) => {
        tab.addEventListener("click", () => {
          indiceModalidad = Number(tab.dataset.idx);
          renderizar();
        });
      });

      const cuerpo = contenedor.querySelector(".cuerpo-modalidad");
      const actual = mods[indiceModalidad];
      if (actual.tipo === "teclado_matematico") renderTeclado(actual, cuerpo);
      else if (actual.tipo === "seleccion_representaciones") renderSeleccion(actual, cuerpo);
      else if (actual.tipo === "construccion_manipulativa") renderConstruccion(actual, cuerpo);
      else if (actual.tipo === "ordenamiento_interactivo") renderOrdenamiento(actual, cuerpo);
    }

    return {
      configurar(datosModalidades) {
        datos = datosModalidades || null;
        abierto = false;
        indiceModalidad = 0;
        renderizar();
      },
      limpiar() {
        datos = null;
        abierto = false;
        indiceModalidad = 0;
        if (contenedor) {
          contenedor.innerHTML = "";
          contenedor.classList.add("oculto");
        }
      },
    };
  }

  global.SigraModalidadesRespuesta = {
    crearControlModalidades: crearControlModalidades,
  };
})(window);
