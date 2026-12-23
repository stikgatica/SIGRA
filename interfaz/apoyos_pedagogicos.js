/**
 * Módulo independiente de renderizadores SVG/DOM reutilizables para apoyos
 * pedagógicos inclusivos de SIGRA.
 *
 * Se utiliza tanto en la pantalla de evaluación estudiantil como en la sección
 * docente "Banco de preguntas y apoyos" (una sola implementación compartida).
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

  function renderRectaNumerica(p) {
    const min = Number(p.min ?? 0);
    const max = Number(p.max ?? 20);
    const paso = Number(p.paso_marcas ?? 5);
    const etiquetadas = new Set((p.marcas_etiquetadas || []).map(Number));
    const ocultas = new Set((p.marcas_ocultas || []).map(Number));
    const ancho = 540;
    const alto = 148;
    const margenX = 36;
    const yLinea = 96;
    const span = Math.max(1, max - min);
    const xDe = (v) => margenX + ((v - min) / span) * (ancho - 2 * margenX);

    const partes = [];
    partes.push(
      `<line x1="${margenX - 14}" y1="${yLinea}" x2="${ancho - margenX + 14}" y2="${yLinea}" stroke="#334155" stroke-width="2.5" />`
    );
    partes.push(
      `<polygon points="${ancho - margenX + 18},${yLinea} ${ancho - margenX + 9},${yLinea - 5} ${ancho - margenX + 9},${yLinea + 5}" fill="#334155" />`
    );
    if (min < 0) {
      partes.push(
        `<polygon points="${margenX - 18},${yLinea} ${margenX - 9},${yLinea - 5} ${margenX - 9},${yLinea + 5}" fill="#334155" />`
      );
    }

    for (let v = min; v <= max; v += paso) {
      const x = xDe(v);
      const esCero = p.referencia_cero && v === 0;
      const esOculta = ocultas.has(v);
      partes.push(
        `<line x1="${x}" y1="${yLinea - (esCero ? 10 : 7)}" x2="${x}" y2="${yLinea + (esCero ? 10 : 7)}" stroke="${esCero ? "#0f172a" : "#475569"}" stroke-width="${esCero ? 2.5 : 1.8}" />`
      );
      if (esOculta) {
        partes.push(
          `<circle cx="${x}" cy="${yLinea}" r="5" fill="#fef3c7" stroke="#d97706" stroke-width="2" />`
        );
      } else if (etiquetadas.size === 0 || etiquetadas.has(v)) {
        partes.push(
          `<text x="${x}" y="${yLinea + 24}" text-anchor="middle" font-size="13" font-weight="${esCero ? "700" : "600"}" fill="${esCero ? "#0f172a" : "#334155"}">${esc(v)}</text>`
        );
      }
    }

    (p.saltos || []).forEach((s) => {
      const x1 = xDe(Number(s.desde));
      const x2 = xDe(Number(s.hasta));
      const xm = (x1 + x2) / 2;
      const yCtrl = yLinea - 44;
      partes.push(
        `<path d="M ${x1} ${yLinea - 4} Q ${xm} ${yCtrl} ${x2} ${yLinea - 4}" fill="none" stroke="#2563eb" stroke-width="2.2" />`
      );
      partes.push(`<circle cx="${x1}" cy="${yLinea}" r="4" fill="#2563eb" />`);
      partes.push(`<circle cx="${x2}" cy="${yLinea}" r="4" fill="#2563eb" />`);
      if (s.etiqueta) {
        partes.push(
          `<text x="${xm}" y="${yLinea - 28}" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8">${esc(s.etiqueta)}</text>`
        );
      }
    });

    if (p.salto_incognita) {
      const s = p.salto_incognita;
      const x1 = xDe(Number(s.desde));
      const x2 = xDe(Number(s.hasta));
      const xm = (x1 + x2) / 2;
      const yCtrl = yLinea - 46;
      partes.push(
        `<path d="M ${x1} ${yLinea - 4} Q ${xm} ${yCtrl} ${x2} ${yLinea - 6}" fill="none" stroke="#d97706" stroke-width="2.4" stroke-dasharray="6 4" />`
      );
      if (s.etiqueta) {
        partes.push(
          `<text x="${xm}" y="${yLinea - 30}" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">${esc(s.etiqueta)}</text>`
        );
      }
      partes.push(
        `<text x="${x2}" y="${yLinea + 26}" text-anchor="middle" font-size="15" font-weight="800" fill="#b45309">${esc(s.destino_etiqueta || "?")}</text>`
      );
    }

    if (p.punto_inicio !== undefined && p.punto_inicio !== null) {
      const xi = xDe(Number(p.punto_inicio));
      partes.push(
        `<circle cx="${xi}" cy="${yLinea}" r="6" fill="#dc2626" stroke="#ffffff" stroke-width="2" />`
      );
      partes.push(
        `<text x="${xi}" y="${yLinea - 14}" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c">Inicio</text>`
      );
    }
    if (p.direccion_flecha) {
      const d = p.direccion_flecha;
      const xStart = xDe(Number(d.desde));
      const xEnd =
        d.sentido === "izquierda"
          ? Math.max(margenX + 10, xStart - 120)
          : Math.min(ancho - margenX - 40, xStart + 165);
      const yArrow = 34;
      partes.push(
        `<line x1="${xStart}" y1="${yArrow}" x2="${xEnd}" y2="${yArrow}" stroke="#059669" stroke-width="3" stroke-dasharray="6 3" />`
      );
      const punta =
        d.sentido === "izquierda"
          ? `${xEnd - 8},${yArrow} ${xEnd + 2},${yArrow - 5} ${xEnd + 2},${yArrow + 5}`
          : `${xEnd + 8},${yArrow} ${xEnd - 2},${yArrow - 5} ${xEnd - 2},${yArrow + 5}`;
      partes.push(`<polygon points="${punta}" fill="#059669" />`);
      partes.push(
        `<text x="${(xStart + xEnd) / 2}" y="${yArrow - 10}" text-anchor="middle" font-size="12" font-weight="700" fill="#047857">${esc(d.etiqueta || "")}</text>`
      );
    }

    return `<svg class="apoyo-svg" viewBox="0 0 ${ancho} ${alto}" role="img" aria-label="Recta numérica de apoyo">${partes.join("")}</svg>`;
  }

  function renderBloquesValorPosicional(p) {
    const grupos = p.grupos || [];
    const op = p.operacion || "";

    const bloquesHtml = grupos.map((g, idx) => {
      const dec = Number(g.decenas || 0);
      const uni = Number(g.unidades || 0);
      const color = esc(g.color || "#2563eb");

      const barrasSvg = [];
      for (let i = 0; i < dec; i++) {
        const x = 6 + i * 20;
        barrasSvg.push(
          `<rect x="${x}" y="4" width="15" height="80" rx="2" fill="${color}" fill-opacity="0.2" stroke="${color}" stroke-width="1.6" />`
        );
        for (let seg = 1; seg < 10; seg++) {
          const y = 4 + seg * 8;
          barrasSvg.push(
            `<line x1="${x}" y1="${y}" x2="${x + 15}" y2="${y}" stroke="${color}" stroke-width="0.9" stroke-opacity="0.7" />`
          );
        }
      }
      const anchoBarras = Math.max(36, dec * 20 + 8);

      const cubosSvg = [];
      for (let i = 0; i < uni; i++) {
        const col = Math.floor(i / 5);
        const fila = i % 5;
        const x = 6 + col * 18;
        const y = 70 - fila * 16;
        cubosSvg.push(
          `<rect x="${x}" y="${y}" width="13" height="13" rx="2" fill="${color}" fill-opacity="0.32" stroke="${color}" stroke-width="1.5" />`
        );
      }
      const colsUni = Math.max(1, Math.ceil(uni / 5));
      const anchoCubos = Math.max(30, colsUni * 18 + 8);

      const separador =
        idx > 0 && op ? `<div class="apoyo-operador-grande" aria-hidden="true">${esc(op)}</div>` : "";
      return `${separador}
        <div class="apoyo-grupo-multibase">
          <div class="apoyo-grupo-titulo">${esc(g.etiqueta)}</div>
          <div class="apoyo-columnas-du">
            <div class="apoyo-col-du">
              <span class="apoyo-etiqueta-du">Decenas (${dec})</span>
              <svg width="${anchoBarras}" height="90" viewBox="0 0 ${anchoBarras} 90" aria-label="${dec} decenas">${barrasSvg.join("")}</svg>
            </div>
            <div class="apoyo-col-du">
              <span class="apoyo-etiqueta-du">Unidades (${uni})</span>
              <svg width="${anchoCubos}" height="90" viewBox="0 0 ${anchoCubos} 90" aria-label="${uni} unidades">${cubosSvg.join("")}</svg>
            </div>
          </div>
        </div>`;
    });

    return `<div class="apoyo-multibase-fila">${bloquesHtml.join("")}</div>`;
  }

  function renderGruposConcretos(p) {
    const modo = p.modo || "matriz";

    if (modo === "marco_diez") {
      const total = Number(p.total || 10);
      const llenos = Math.max(0, Math.min(total, Number(p.llenos || 0)));
      const color = esc(p.color || "#2563eb");
      const tam = 44;
      const x0 = 20;
      const y0 = 14;
      const svg = [];
      for (let i = 0; i < total; i++) {
        const fila = Math.floor(i / 5);
        const col = i % 5;
        const x = x0 + col * tam;
        const y = y0 + fila * tam;
        svg.push(`<rect x="${x}" y="${y}" width="${tam}" height="${tam}" fill="#ffffff" stroke="#334155" stroke-width="2" />`);
        if (i < llenos) {
          svg.push(`<circle cx="${x + tam / 2}" cy="${y + tam / 2}" r="14" fill="${color}" fill-opacity="0.3" stroke="${color}" stroke-width="2.2" />`);
        }
      }
      if (p.leyenda) {
        svg.push(`<text x="${x0 + (5 * tam) / 2}" y="${y0 + 2 * tam + 22}" text-anchor="middle" font-size="12" fill="#475569">${esc(p.leyenda)}</text>`);
      }
      return `<svg class="apoyo-svg" viewBox="0 0 260 132" style="max-width:260px;" role="img" aria-label="Marco de 10">${svg.join("")}</svg>`;
    }

    if (modo === "reparto") {
      const total = Number(p.total_elementos || 12);
      const nGrupos = Number(p.cantidad_grupos || 4);
      const color = esc(p.color || "#d97706");
      const fichas = Array.from(
        { length: total },
        () => `<span class="apoyo-ficha-concreta" style="border-color:${color}; background:${color}22;" aria-hidden="true"></span>`
      ).join("");
      const cajas = Array.from(
        { length: nGrupos },
        (_, i) => `<div class="apoyo-caja-reparto"><span>${esc(p.etiqueta_grupo || "Grupo")} ${i + 1}</span><strong>?</strong></div>`
      ).join("");
      return `
        <div class="apoyo-reparto-wrap">
          <div class="apoyo-reparto-titulo">${esc(p.etiqueta_total || `${total} elementos`)}</div>
          <div class="apoyo-reparto-fichas">${fichas}</div>
          <div class="apoyo-reparto-cajas">${cajas}</div>
        </div>`;
    }

    if (modo === "filas_comparadas") {
      const filasHtml = (p.filas || [])
        .map((f) => {
          const color = esc(f.color || "#2563eb");
          const fichas = Array.from(
            { length: Number(f.cantidad || 0) },
            () => `<span class="apoyo-ficha-concreta" style="border-color:${color}; background:${color}2e;" aria-hidden="true"></span>`
          ).join("");
          return `
            <div class="apoyo-picto-fila">
              <span class="apoyo-picto-etiqueta">${esc(f.etiqueta)}</span>
              <div class="apoyo-reparto-fichas">${fichas}</div>
            </div>`;
        })
        .join("");
      return `<div class="apoyo-pictograma">${filasHtml}</div>`;
    }

    const filas = Number(p.filas || 1);
    const cols = Number(p.columnas || 1);
    const color = esc(p.color || "#2563eb");
    const paso = 28;
    const offsetX = 56;
    const offsetY = 34;
    const ancho = offsetX + cols * paso + 24;
    const alto = offsetY + filas * paso + 18;

    const svg = [];
    if (p.etiqueta_columnas) {
      svg.push(
        `<text x="${offsetX + ((cols - 1) * paso) / 2}" y="18" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">${esc(p.etiqueta_columnas)}</text>`
      );
    }
    for (let f = 0; f < filas; f++) {
      const cy = offsetY + f * paso + 8;
      svg.push(
        `<text x="${offsetX - 18}" y="${cy + 4}" text-anchor="end" font-size="11" font-weight="600" fill="#64748b">${f + 1}</text>`
      );
      for (let c = 0; c < cols; c++) {
        const cx = offsetX + c * paso;
        svg.push(
          `<circle cx="${cx}" cy="${cy}" r="8.5" fill="${color}" fill-opacity="0.22" stroke="${color}" stroke-width="2" />`
        );
      }
    }
    if (p.etiqueta_filas) {
      svg.push(
        `<text x="14" y="${offsetY + ((filas - 1) * paso) / 2 + 8}" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" transform="rotate(-90 14 ${offsetY + ((filas - 1) * paso) / 2 + 8})">${esc(p.etiqueta_filas)}</text>`
      );
    }
    return `<svg class="apoyo-svg" viewBox="0 0 ${ancho} ${alto}" style="max-width:${Math.max(300, ancho)}px;" role="img" aria-label="Arreglo rectangular de ${filas} filas por ${cols} fichas">${svg.join("")}</svg>`;
  }

  function renderModeloFraccion(p) {
    const variante = p.variante || "barra_simple";

    if (variante === "barra_simple") {
      const total = Math.max(1, Number(p.partes_totales || 4));
      const pintadas = Math.max(0, Math.min(total, Number(p.partes_pintadas || 0)));
      const color = esc(p.color || "#2563eb");
      const anchoBarra = 420;
      const x0 = 30;
      const y0 = 24;
      const h = 48;
      const wCelda = anchoBarra / total;
      const svg = [];
      for (let i = 0; i < total; i++) {
        const rellena = i < pintadas;
        svg.push(
          `<rect x="${x0 + i * wCelda}" y="${y0}" width="${wCelda}" height="${h}" fill="${rellena ? color : "#f8fafc"}" fill-opacity="${rellena ? "0.35" : "1"}" stroke="#334155" stroke-width="1.8" />`
        );
      }
      if (p.leyenda) {
        svg.push(
          `<text x="${x0 + anchoBarra / 2}" y="${y0 + h + 22}" text-anchor="middle" font-size="12" fill="#475569">${esc(p.leyenda)}</text>`
        );
      }
      return `<svg class="apoyo-svg" viewBox="0 0 480 105" role="img" aria-label="Barra fraccionaria">${svg.join("")}</svg>`;
    }

    if (variante === "barras_comparadas") {
      const barras = p.barras || [];
      const anchoBarra = 340;
      const x0 = 140;
      const alto = 24 + barras.length * 46;
      const svg = [];
      barras.forEach((b, idx) => {
        const y = 16 + idx * 46;
        const total = Math.max(1, Number(b.partes_totales || 1));
        const pintadas = Math.max(0, Math.min(total, Number(b.partes_pintadas || 0)));
        const wCelda = anchoBarra / total;
        const color = esc(b.color || "#2563eb");
        svg.push(
          `<text x="${x0 - 10}" y="${y + 21}" text-anchor="end" font-size="12" font-weight="700" fill="#1e293b">${esc(b.etiqueta)}</text>`
        );
        for (let i = 0; i < total; i++) {
          const rellena = i < pintadas;
          svg.push(
            `<rect x="${x0 + i * wCelda}" y="${y}" width="${wCelda}" height="32" fill="${rellena ? color : "#f8fafc"}" fill-opacity="${rellena ? "0.35" : "1"}" stroke="#334155" stroke-width="1.6" />`
          );
        }
      });
      return `<svg class="apoyo-svg" viewBox="0 0 505 ${alto}" role="img" aria-label="Barras fraccionarias comparadas">${svg.join("")}</svg>`;
    }

    if (variante === "cuadricula_cien") {
      const tam = 18;
      const x0 = 30;
      const y0 = 14;
      const lado = tam * 10;
      const color = esc(p.color || "#2563eb");
      const nPintados = p.cuadritos_pintados != null ? Number(p.cuadritos_pintados) : null;
      const svg = [];
      let idx = 0;
      for (let f = 0; f < 10; f++) {
        for (let c = 0; c < 10; c++) {
          const pintado =
            nPintados !== null
              ? idx < nPintados
              : p.divisiones_iguales === 4 && p.partes_pintadas === 1 && f < 5 && c < 5;
          svg.push(
            `<rect x="${x0 + c * tam}" y="${y0 + f * tam}" width="${tam}" height="${tam}" fill="${pintado ? color : "#ffffff"}" fill-opacity="${pintado ? "0.42" : "1"}" stroke="#cbd5e1" stroke-width="1" />`
          );
          idx++;
        }
      }
      svg.push(`<rect x="${x0}" y="${y0}" width="${lado}" height="${lado}" fill="none" stroke="#1e293b" stroke-width="2" />`);
      if (p.divisiones_iguales === 4) {
        svg.push(`<line x1="${x0 + lado / 2}" y1="${y0}" x2="${x0 + lado / 2}" y2="${y0 + lado}" stroke="#1e293b" stroke-width="2.2" />`);
        svg.push(`<line x1="${x0}" y1="${y0 + lado / 2}" x2="${x0 + lado}" y2="${y0 + lado / 2}" stroke="#1e293b" stroke-width="2.2" />`);
      }
      if (p.leyenda) {
        svg.push(`<text x="${x0 + lado / 2}" y="${y0 + lado + 22}" text-anchor="middle" font-size="11.5" fill="#475569">${esc(p.leyenda)}</text>`);
      }
      return `<svg class="apoyo-svg" viewBox="0 0 260 228" style="max-width:260px;" role="img" aria-label="Cuadrícula de 100 partes">${svg.join("")}</svg>`;
    }

    if (variante === "area_producto") {
      const cols = Math.max(1, Number(p.columnas || 5));
      const colsM = Math.max(0, Math.min(cols, Number(p.columnas_marcadas || 0)));
      const filas = Math.max(1, Number(p.filas || 3));
      const filasM = Math.max(0, Math.min(filas, Number(p.filas_marcadas || 0)));
      const x0 = 128;
      const y0 = 36;
      const wC = 52;
      const hF = 40;
      const svg = [];
      for (let f = 0; f < filas; f++) {
        for (let c = 0; c < cols; c++) {
          const enCol = c < colsM;
          const enDoble = enCol && f < filasM;
          let fill = "#f8fafc";
          if (enDoble) fill = "#10b981";
          else if (enCol) fill = "#bfdbfe";
          svg.push(
            `<rect x="${x0 + c * wC}" y="${y0 + f * hF}" width="${wC}" height="${hF}" fill="${fill}" fill-opacity="${enDoble ? "0.65" : "0.7"}" stroke="#334155" stroke-width="1.6" />`
          );
        }
      }
      svg.push(`<line x1="${x0}" y1="${y0 - 10}" x2="${x0 + colsM * wC}" y2="${y0 - 10}" stroke="#1d4ed8" stroke-width="2.5" />`);
      svg.push(`<text x="${x0 + (colsM * wC) / 2}" y="${y0 - 16}" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8">${esc(p.etiqueta_columnas || "")}</text>`);
      svg.push(`<line x1="${x0 - 10}" y1="${y0}" x2="${x0 - 10}" y2="${y0 + filasM * hF}" stroke="#047857" stroke-width="2.5" />`);
      svg.push(`<text x="${x0 - 16}" y="${y0 + (filasM * hF) / 2 + 4}" text-anchor="end" font-size="11" font-weight="700" fill="#047857">${esc(p.etiqueta_filas || "")}</text>`);
      const alto = y0 + filas * hF + 26;
      return `<svg class="apoyo-svg" viewBox="0 0 420 ${alto}" role="img" aria-label="Modelo de área fraccionaria">${svg.join("")}</svg>`;
    }

    return "";
  }

  function renderBalanzaIgualdad(p) {
    const inclinada = p.estado === "inclinada_izquierda";
    const neutra = p.estado === "comparacion_neutra";
    const yIzq = inclinada ? 104 : 92;
    const yDer = inclinada ? 80 : 92;
    const svg = [];

    svg.push(`<polygon points="210,168 270,168 240,126" fill="#cbd5e1" stroke="#475569" stroke-width="2" />`);
    svg.push(`<line x1="100" y1="${yIzq + 24}" x2="380" y2="${yDer + 24}" stroke="#334155" stroke-width="4" stroke-linecap="round" />`);
    svg.push(`<circle cx="240" cy="${(yIzq + yDer) / 2 + 24}" r="6" fill="#1e293b" />`);
    if (neutra) {
      svg.push(`<circle cx="240" cy="64" r="16" fill="#fef3c7" stroke="#d97706" stroke-width="2" />`);
      svg.push(`<text x="240" y="70" text-anchor="middle" font-size="16" font-weight="800" fill="#b45309">?</text>`);
    }

    svg.push(`<line x1="56" y1="${yIzq + 20}" x2="170" y2="${yIzq + 20}" stroke="#1e293b" stroke-width="3.5" />`);
    svg.push(`<line x1="310" y1="${yDer + 20}" x2="424" y2="${yDer + 20}" stroke="#1e293b" stroke-width="3.5" />`);

    function dibujarContenido(lado, cx, yBase) {
      if (!lado) return;
      if (lado.tipo === "cubos" || lado.tipo === "cubos_con_incognita") {
        const n = Number(lado.cantidad || 0);
        for (let i = 0; i < n; i++) {
          const col = i % 5;
          const fila = Math.floor(i / 5);
          const x = cx - 44 + col * 18;
          const y = yBase - 16 - fila * 18;
          svg.push(`<rect x="${x}" y="${y}" width="15" height="15" rx="2" fill="#3b82f6" fill-opacity="0.35" stroke="#1d4ed8" stroke-width="1.5" />`);
        }
        if (lado.tipo === "cubos_con_incognita") {
          svg.push(`<rect x="${cx + 22}" y="${yBase - 34}" width="26" height="26" rx="4" fill="#fef3c7" stroke="#d97706" stroke-width="2" stroke-dasharray="4 3" />`);
          svg.push(`<text x="${cx + 35}" y="${yBase - 16}" text-anchor="middle" font-size="14" font-weight="800" fill="#b45309">?</text>`);
        }
      } else if (lado.tipo === "bloques_algebraicos") {
        const grupos = Number(lado.grupos || 2);
        const w = grupos >= 4 ? 26 : grupos === 1 ? 74 : 48;
        const inicio = cx - (grupos * (w + 6) - 6) / 2;
        for (let i = 0; i < grupos; i++) {
          const x = inicio + i * (w + 6);
          svg.push(`<rect x="${x}" y="${yBase - 34}" width="${w}" height="30" rx="5" fill="#dbeafe" stroke="#2563eb" stroke-width="2" />`);
          svg.push(`<text x="${x + w / 2}" y="${yBase - 15}" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">${esc(lado.expresion || "x")}</text>`);
        }
      } else if (lado.tipo === "bloque_constante") {
        svg.push(`<rect x="${cx - 38}" y="${yBase - 34}" width="76" height="30" rx="5" fill="#dcfce7" stroke="#059669" stroke-width="2" />`);
        svg.push(`<text x="${cx}" y="${yBase - 14}" text-anchor="middle" font-size="14" font-weight="800" fill="#065f46">${esc(lado.valor || "")}</text>`);
      }
      if (lado.etiqueta) {
        svg.push(`<text x="${cx}" y="${yBase + 38}" text-anchor="middle" font-size="12" font-weight="700" fill="#334155">${esc(lado.etiqueta)}</text>`);
      }
    }

    dibujarContenido(p.izquierdo, 113, yIzq + 18);
    dibujarContenido(p.derecho, 367, yDer + 18);

    return `<svg class="apoyo-svg" viewBox="0 0 480 182" role="img" aria-label="Balanza matemática de apoyo">${svg.join("")}</svg>`;
  }

  function renderPatronSecuencia(p) {
    if (p.variante === "tabla_entrada_salida") {
      const filas = (p.filas || [])
        .map((f) => {
          const esInc = String(f[1]).trim() === "?";
          return `<tr><td>${esc(f[0])}</td><td class="apoyo-flecha-celda">→</td><td class="${esInc ? "apoyo-incognita" : ""}">${esc(f[1])}</td></tr>`;
        })
        .join("");
      return `
        <table class="apoyo-tabla">
          <thead>
            <tr><th>${esc(p.encabezado_entrada || "Entrada")}</th><th></th><th>${esc(p.encabezado_salida || "Salida")}</th></tr>
          </thead>
          <tbody>${filas}</tbody>
        </table>`;
    }

    const items = p.elementos || [];
    const tarjetas = items
      .map((el, idx) => {
        const esInc = String(el).trim() === "?";
        const flecha = idx < items.length - 1 ? `<span class="apoyo-secuencia-flecha" aria-hidden="true">→</span>` : "";
        return `<span class="apoyo-tarjeta-secuencia ${esInc ? "incognita" : ""}">${esc(el)}</span>${flecha}`;
      })
      .join("");
    return `<div class="apoyo-secuencia-fila">${tarjetas}</div>`;
  }

  function renderCuadriculaPlano(p) {
    const variante = p.variante || "cuadricula_letras";

    if (variante === "cuadricula_letras") {
      const cols = p.columnas || ["A", "B", "C", "D"];
      const filas = p.filas || [1, 2, 3, 4];
      const tam = 44;
      const x0 = 42;
      const y0 = 18;
      const svg = [];
      for (let r = 0; r < filas.length; r++) {
        const filaNum = filas[filas.length - 1 - r];
        svg.push(`<text x="${x0 - 14}" y="${y0 + r * tam + tam / 2 + 5}" text-anchor="end" font-size="13" font-weight="700" fill="#334155">${esc(filaNum)}</text>`);
        for (let c = 0; c < cols.length; c++) {
          const x = x0 + c * tam;
          const y = y0 + r * tam;
          svg.push(`<rect x="${x}" y="${y}" width="${tam}" height="${tam}" fill="#ffffff" stroke="#94a3b8" stroke-width="1.4" />`);
          if (p.marcador && p.marcador.col === cols[c] && Number(p.marcador.fila) === Number(filaNum)) {
            const cx = x + tam / 2;
            const cy = y + tam / 2;
            const glifo = p.marcador.simbolo === "escuela" ? "🏫" : "★";
            svg.push(`<text x="${cx}" y="${cy + 8}" text-anchor="middle" font-size="22" fill="#d97706">${glifo}</text>`);
          }
        }
      }
      cols.forEach((col, c) => {
        svg.push(`<text x="${x0 + c * tam + tam / 2}" y="${y0 + filas.length * tam + 22}" text-anchor="middle" font-size="13" font-weight="700" fill="#334155">${esc(col)}</text>`);
      });
      let extraW = 24;
      if (p.indicador_norte) {
        const nx = x0 + cols.length * tam + 26;
        svg.push(`<text x="${nx}" y="${y0 + 18}" text-anchor="middle" font-size="12" font-weight="800" fill="#1d4ed8">N</text>`);
        svg.push(`<line x1="${nx}" y1="${y0 + 52}" x2="${nx}" y2="${y0 + 26}" stroke="#1d4ed8" stroke-width="2.2" />`);
        svg.push(`<polygon points="${nx},${y0 + 22} ${nx - 5},${y0 + 31} ${nx + 5},${y0 + 31}" fill="#1d4ed8" />`);
        extraW = 54;
      }
      const ancho = x0 + cols.length * tam + extraW;
      const alto = y0 + filas.length * tam + 36;
      return `<svg class="apoyo-svg" viewBox="0 0 ${ancho} ${alto}" style="max-width:${ancho}px;" role="img" aria-label="Cuadrícula de ubicación">${svg.join("")}</svg>`;
    }

    if (variante === "traslacion") {
      const cols = Number(p.columnas || 8);
      const filas = Number(p.filas || 5);
      const tam = 36;
      const x0 = 44;
      const y0 = 26;
      const svg = [];
      for (let r = 0; r < filas; r++) {
        const filaNum = filas - r;
        svg.push(`<text x="${x0 - 10}" y="${y0 + r * tam + tam / 2 + 4}" text-anchor="end" font-size="11" font-weight="700" fill="#475569">${filaNum}</text>`);
        for (let c = 0; c < cols; c++) {
          svg.push(`<rect x="${x0 + c * tam}" y="${y0 + r * tam}" width="${tam}" height="${tam}" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" />`);
        }
      }
      for (let c = 1; c <= cols; c++) {
        svg.push(`<text x="${x0 + (c - 1) * tam + tam / 2}" y="${y0 + filas * tam + 18}" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">${c}</text>`);
      }
      if (p.punto_inicial) {
        const px = x0 + (Number(p.punto_inicial.x) - 1) * tam + tam / 2;
        const py = y0 + (filas - Number(p.punto_inicial.y)) * tam + tam / 2;
        svg.push(`<circle cx="${px}" cy="${py}" r="6.5" fill="#2563eb" stroke="#ffffff" stroke-width="2" />`);
      }
      if (p.desplazamiento && p.desplazamiento.etiqueta) {
        svg.push(`<text x="${x0 + (cols * tam) / 2}" y="16" text-anchor="middle" font-size="12" font-weight="700" fill="#047857">${esc(p.desplazamiento.etiqueta)}</text>`);
      }
      const ancho = x0 + cols * tam + 20;
      const alto = y0 + filas * tam + 30;
      return `<svg class="apoyo-svg" viewBox="0 0 ${ancho} ${alto}" style="max-width:${ancho}px;" role="img" aria-label="Cuadrícula de traslación">${svg.join("")}</svg>`;
    }

    if (variante === "primer_cuadrante") {
      const maxX = Number(p.max_x || 6);
      const maxY = Number(p.max_y || 6);
      const tam = 36;
      const x0 = 42;
      const y0 = 18;
      const yBase = y0 + maxY * tam;
      const svg = [];
      for (let i = 0; i <= maxX; i++) {
        const x = x0 + i * tam;
        svg.push(`<line x1="${x}" y1="${y0}" x2="${x}" y2="${yBase}" stroke="${i === 0 ? "#1e293b" : "#cbd5e1"}" stroke-width="${i === 0 ? 2.2 : 1}" />`);
        svg.push(`<text x="${x}" y="${yBase + 18}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">${i}</text>`);
      }
      for (let j = 0; j <= maxY; j++) {
        const y = yBase - j * tam;
        svg.push(`<line x1="${x0}" y1="${y}" x2="${x0 + maxX * tam}" y2="${y}" stroke="${j === 0 ? "#1e293b" : "#cbd5e1"}" stroke-width="${j === 0 ? 2.2 : 1}" />`);
        if (j > 0) {
          svg.push(`<text x="${x0 - 12}" y="${y + 4}" text-anchor="end" font-size="11" font-weight="700" fill="#334155">${j}</text>`);
        }
      }
      svg.push(`<text x="${x0 + maxX * tam + 14}" y="${yBase + 4}" font-size="12" font-weight="800" fill="#1e293b">X</text>`);
      svg.push(`<text x="${x0 - 4}" y="${y0 - 4}" text-anchor="middle" font-size="12" font-weight="800" fill="#1e293b">Y</text>`);

      if (p.recorrido) {
        const rx = x0 + Number(p.recorrido.x) * tam;
        const ry = yBase - Number(p.recorrido.y) * tam;
        svg.push(`<line x1="${x0}" y1="${yBase}" x2="${rx}" y2="${yBase}" stroke="#2563eb" stroke-width="3" stroke-dasharray="5 4" />`);
        svg.push(`<line x1="${rx}" y1="${yBase}" x2="${rx}" y2="${ry}" stroke="#059669" stroke-width="3" stroke-dasharray="5 4" />`);
        svg.push(`<circle cx="${rx}" cy="${ry}" r="6" fill="#dc2626" stroke="#ffffff" stroke-width="2" />`);
        svg.push(`<text x="${rx + 10}" y="${ry - 6}" font-size="13" font-weight="800" fill="#b91c1c">${esc(p.etiqueta_punto || "P")}</text>`);
      }
      const ancho = x0 + maxX * tam + 30;
      const alto = yBase + 32;
      return `<svg class="apoyo-svg" viewBox="0 0 ${ancho} ${alto}" style="max-width:${ancho}px;" role="img" aria-label="Primer cuadrante del plano cartesiano">${svg.join("")}</svg>`;
    }

    if (variante === "plano_cartesiano") {
      const min = Number(p.min ?? -5);
      const max = Number(p.max ?? 5);
      const tam = 24;
      const pasos = max - min;
      const x0 = 28;
      const y0 = 20;
      const lado = pasos * tam;
      const xCero = x0 + (0 - min) * tam;
      const yCero = y0 + (max - 0) * tam;
      const svg = [];
      for (let v = min; v <= max; v++) {
        const x = x0 + (v - min) * tam;
        const y = y0 + (max - v) * tam;
        const esEjeY = v === 0;
        const esEjeX = v === 0;
        svg.push(`<line x1="${x}" y1="${y0}" x2="${x}" y2="${y0 + lado}" stroke="${esEjeY ? (p.destacar_eje === "y" ? "#d97706" : "#1e293b") : "#e2e8f0"}" stroke-width="${esEjeY ? (p.destacar_eje === "y" ? 3 : 2) : 1}" />`);
        svg.push(`<line x1="${x0}" y1="${y}" x2="${x0 + lado}" y2="${y}" stroke="${esEjeX ? (p.destacar_eje === "x" ? "#d97706" : "#1e293b") : "#e2e8f0"}" stroke-width="${esEjeX ? (p.destacar_eje === "x" ? 3 : 2) : 1}" />`);
        if (v !== 0 && v % 2 !== 0 && Math.abs(v) <= 5) {
          svg.push(`<text x="${x}" y="${yCero + 13}" text-anchor="middle" font-size="9.5" fill="#475569">${v}</text>`);
          svg.push(`<text x="${xCero - 6}" y="${y + 3}" text-anchor="end" font-size="9.5" fill="#475569">${v}</text>`);
        }
      }
      svg.push(`<text x="${x0 + lado + 10}" y="${yCero + 4}" font-size="11" font-weight="800" fill="${p.destacar_eje === "x" ? "#b45309" : "#1e293b"}">X</text>`);
      svg.push(`<text x="${xCero}" y="${y0 - 6}" text-anchor="middle" font-size="11" font-weight="800" fill="${p.destacar_eje === "y" ? "#b45309" : "#1e293b"}">Y</text>`);
      if (p.punto) {
        const px = x0 + (Number(p.punto.x) - min) * tam;
        const py = y0 + (max - Number(p.punto.y)) * tam;
        svg.push(`<circle cx="${px}" cy="${py}" r="5.5" fill="#2563eb" stroke="#ffffff" stroke-width="1.8" />`);
        svg.push(`<text x="${px + 8}" y="${py - 6}" font-size="11" font-weight="700" fill="#1d4ed8">${esc(p.punto.etiqueta || "P")}</text>`);
      }
      const alto = y0 + lado + (p.leyenda ? 30 : 16);
      if (p.leyenda) {
        svg.push(`<text x="${x0 + lado / 2}" y="${y0 + lado + 20}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">${esc(p.leyenda)}</text>`);
      }
      return `<svg class="apoyo-svg" viewBox="0 0 ${x0 + lado + 26} ${alto}" style="max-width:320px;" role="img" aria-label="Plano cartesiano">${svg.join("")}</svg>`;
    }

    return "";
  }

  function renderFiguraGeometrica(p) {
    const fig = p.figura || "cuadrado";

    if (fig === "cuadrado") {
      const lado = esc(p.lado || "");
      const interior = p.etiqueta_interior
        ? `<text x="130" y="94" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">${esc(p.etiqueta_interior)}</text>`
        : "";
      return `
        <svg class="apoyo-svg" viewBox="0 0 260 180" style="max-width:260px;" role="img" aria-label="Cuadrado de lado ${lado}">
          <rect x="75" y="34" width="110" height="110" fill="#dbeafe" fill-opacity="0.4" stroke="#2563eb" stroke-width="3.2" />
          ${interior}
          <text x="130" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">${lado}</text>
          <text x="130" y="164" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">${lado}</text>
          <text x="64" y="93" text-anchor="end" font-size="13" font-weight="700" fill="#1e3a8a">${lado}</text>
          <text x="196" y="93" text-anchor="start" font-size="13" font-weight="700" fill="#1e3a8a">${lado}</text>
        </svg>`;
    }

    if (fig === "triangulo_base_altura") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 300 180" style="max-width:300px;" role="img" aria-label="Triángulo con base y altura">
          <polygon points="45,145 255,145 150,32" fill="#dbeafe" fill-opacity="0.4" stroke="#2563eb" stroke-width="2.6" />
          <line x1="150" y1="32" x2="150" y2="145" stroke="#dc2626" stroke-width="2" stroke-dasharray="5 4" />
          <rect x="150" y="133" width="12" height="12" fill="none" stroke="#dc2626" stroke-width="1.6" />
          <text x="150" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">Base: ${esc(p.base)}</text>
          <text x="160" y="94" text-anchor="start" font-size="13" font-weight="700" fill="#b91c1c">h = ${esc(p.altura)}</text>
        </svg>`;
    }

    if (fig === "triangulo_lados") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 300 180" style="max-width:300px;" role="img" aria-label="Triángulo con medidas de lados">
          <polygon points="45,148 255,148 150,36" fill="#dbeafe" fill-opacity="0.4" stroke="#2563eb" stroke-width="2.6" />
          <text x="82" y="88" text-anchor="end" font-size="13" font-weight="700" fill="#1e3a8a">${esc(p.lado_izq)}</text>
          <text x="218" y="88" text-anchor="start" font-size="13" font-weight="700" fill="#1e3a8a">${esc(p.lado_der)}</text>
          <text x="150" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#047857">${esc(p.base)}</text>
        </svg>`;
    }

    if (fig === "triangulo_angulos") {
      const ang = p.angulos || ["", "", "?"];
      return `
        <svg class="apoyo-svg" viewBox="0 0 300 180" style="max-width:300px;" role="img" aria-label="Triángulo con ángulos interiores">
          <polygon points="45,148 255,148 165,30" fill="#f1f5f9" stroke="#334155" stroke-width="2.4" />
          <path d="M 73 148 A 28 28 0 0 0 64 128" fill="none" stroke="#2563eb" stroke-width="2.2" />
          <path d="M 227 148 A 28 28 0 0 1 238 126" fill="none" stroke="#059669" stroke-width="2.2" />
          <path d="M 150 50 A 24 24 0 0 0 180 50" fill="none" stroke="#d97706" stroke-width="2.4" stroke-dasharray="4 3" />
          <text x="82" y="138" font-size="13" font-weight="700" fill="#1d4ed8">${esc(ang[0])}</text>
          <text x="196" y="138" font-size="13" font-weight="700" fill="#047857">${esc(ang[1])}</text>
          <text x="165" y="72" text-anchor="middle" font-size="15" font-weight="800" fill="#b45309">${esc(ang[2])}</text>
        </svg>`;
    }

    if (fig === "trapecio") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 320 185" style="max-width:320px;" role="img" aria-label="Trapecio con bases y altura">
          <polygon points="45,145 275,145 225,45 95,45" fill="#dbeafe" fill-opacity="0.4" stroke="#2563eb" stroke-width="2.6" />
          <line x1="115" y1="45" x2="115" y2="145" stroke="#dc2626" stroke-width="2" stroke-dasharray="5 4" />
          <rect x="115" y="133" width="12" height="12" fill="none" stroke="#dc2626" stroke-width="1.6" />
          <text x="160" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">Base menor: ${esc(p.base_menor)}</text>
          <text x="160" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">Base mayor: ${esc(p.base_mayor)}</text>
          <text x="126" y="100" text-anchor="start" font-size="13" font-weight="700" fill="#b91c1c">h = ${esc(p.altura)}</text>
        </svg>`;
    }

    if (fig === "triangulo_rectangulo") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 300 185" style="max-width:300px;" role="img" aria-label="Triángulo rectángulo">
          <polygon points="65,148 245,148 65,36" fill="#dbeafe" fill-opacity="0.4" stroke="#2563eb" stroke-width="2.6" />
          <rect x="65" y="132" width="16" height="16" fill="none" stroke="#1e293b" stroke-width="1.8" />
          <text x="54" y="96" text-anchor="end" font-size="13" font-weight="700" fill="#1e3a8a">${esc(p.cateto_a)}</text>
          <text x="155" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">${esc(p.cateto_b)}</text>
          <text x="172" y="84" text-anchor="start" font-size="15" font-weight="800" fill="#b45309">c = ${esc(p.hipotenusa || "?")}</text>
        </svg>`;
    }

    if (fig === "rectangulo_cuadriculado") {
      const cols = Number(p.columnas || 5);
      const filas = Number(p.filas || 3);
      const tam = 36;
      const x0 = 56;
      const y0 = 26;
      const svg = [];
      for (let f = 0; f < filas; f++) {
        for (let c = 0; c < cols; c++) {
          svg.push(`<rect x="${x0 + c * tam}" y="${y0 + f * tam}" width="${tam}" height="${tam}" fill="#dbeafe" fill-opacity="0.38" stroke="#2563eb" stroke-width="1.4" />`);
        }
      }
      svg.push(`<rect x="${x0}" y="${y0}" width="${cols * tam}" height="${filas * tam}" fill="none" stroke="#1e3a8a" stroke-width="2.4" />`);
      svg.push(`<text x="${x0 + (cols * tam) / 2}" y="${y0 + filas * tam + 22}" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">${esc(p.largo)}</text>`);
      svg.push(`<text x="${x0 - 10}" y="${y0 + (filas * tam) / 2 + 4}" text-anchor="end" font-size="13" font-weight="700" fill="#1e3a8a">${esc(p.ancho)}</text>`);
      return `<svg class="apoyo-svg" viewBox="0 0 ${x0 + cols * tam + 30} ${y0 + filas * tam + 36}" style="max-width:300px;" role="img" aria-label="Rectángulo cuadriculado">${svg.join("")}</svg>`;
    }

    if (fig === "rectangulos_comparados") {
      const a = p.rect_a || { etiqueta: "A", w: 6, h: 2, dim: "6 × 2" };
      const b = p.rect_b || { etiqueta: "B", w: 4, h: 4, dim: "4 × 4" };
      const escPx = 22;
      return `
        <svg class="apoyo-svg" viewBox="0 0 380 150" style="max-width:380px;" role="img" aria-label="Comparación de dos rectángulos">
          <rect x="24" y="54" width="${a.w * escPx}" height="${a.h * escPx}" fill="#dbeafe" stroke="#2563eb" stroke-width="2.4" />
          <text x="${24 + (a.w * escPx) / 2}" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">${esc(a.etiqueta)}</text>
          <text x="${24 + (a.w * escPx) / 2}" y="${54 + a.h * escPx + 18}" text-anchor="middle" font-size="12" font-weight="600" fill="#334155">${esc(a.dim)}</text>
          <rect x="220" y="32" width="${b.w * escPx}" height="${b.h * escPx}" fill="#dcfce7" stroke="#059669" stroke-width="2.4" />
          <text x="${220 + (b.w * escPx) / 2}" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">${esc(b.etiqueta)}</text>
          <text x="${220 + (b.w * escPx) / 2}" y="${32 + b.h * escPx + 18}" text-anchor="middle" font-size="12" font-weight="600" fill="#334155">${esc(b.dim)}</text>
        </svg>`;
    }

    if (fig === "cubo_arista") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 260 185" style="max-width:260px;" role="img" aria-label="Cubo de arista ${esc(p.arista)}">
          <polygon points="75,65 155,65 155,145 75,145" fill="#dbeafe" fill-opacity="0.55" stroke="#2563eb" stroke-width="2.2" />
          <polygon points="75,65 110,35 190,35 155,65" fill="#bfdbfe" fill-opacity="0.6" stroke="#2563eb" stroke-width="2.2" />
          <polygon points="155,65 190,35 190,115 155,145" fill="#93c5fd" fill-opacity="0.55" stroke="#2563eb" stroke-width="2.2" />
          <line x1="110" y1="35" x2="110" y2="115" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 3" />
          <line x1="75" y1="145" x2="110" y2="115" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 3" />
          <line x1="110" y1="115" x2="190" y2="115" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 3" />
          <text x="115" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">Arista: ${esc(p.arista)}</text>
        </svg>`;
    }

    if (fig === "paralelepipedo") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 300 185" style="max-width:300px;" role="img" aria-label="Paralelepípedo">
          <polygon points="55,70 185,70 185,145 55,145" fill="#dbeafe" fill-opacity="0.55" stroke="#2563eb" stroke-width="2.2" />
          <polygon points="55,70 105,36 235,36 185,70" fill="#bfdbfe" fill-opacity="0.6" stroke="#2563eb" stroke-width="2.2" />
          <polygon points="185,70 235,36 235,111 185,145" fill="#93c5fd" fill-opacity="0.55" stroke="#2563eb" stroke-width="2.2" />
          <text x="120" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">Largo: ${esc(p.largo)}</text>
          <text x="225" y="142" text-anchor="start" font-size="12" font-weight="700" fill="#047857">Ancho: ${esc(p.ancho)}</text>
          <text x="45" y="112" text-anchor="end" font-size="12" font-weight="700" fill="#b91c1c">Alto: ${esc(p.alto)}</text>
        </svg>`;
    }

    if (fig === "circulo_diametro") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 260 180" style="max-width:260px;" role="img" aria-label="Círculo con diámetro">
          <circle cx="130" cy="90" r="64" fill="#dbeafe" fill-opacity="0.32" stroke="#2563eb" stroke-width="3.2" />
          <line x1="66" y1="90" x2="194" y2="90" stroke="#dc2626" stroke-width="2.2" stroke-dasharray="5 3" />
          <circle cx="130" cy="90" r="3.5" fill="#dc2626" />
          <text x="130" y="80" text-anchor="middle" font-size="13" font-weight="800" fill="#b91c1c">${esc(p.diametro)}</text>
        </svg>`;
    }

    if (fig === "prisma_triangular") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 320 190" style="max-width:320px;" role="img" aria-label="Prisma recto de base triangular">
          <polygon points="65,145 175,145 65,78" fill="#dbeafe" fill-opacity="0.65" stroke="#2563eb" stroke-width="2.2" />
          <polygon points="65,78 135,40 245,107 175,145" fill="#bfdbfe" fill-opacity="0.45" stroke="#2563eb" stroke-width="2.2" />
          <line x1="135" y1="40" x2="135" y2="107" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 3" />
          <line x1="65" y1="145" x2="135" y2="107" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 3" />
          <line x1="135" y1="107" x2="245" y2="107" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 3" />
          <rect x="65" y="133" width="12" height="12" fill="none" stroke="#1e293b" stroke-width="1.5" />
          <text x="120" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">Base tri.: ${esc(p.base_tri)}</text>
          <text x="56" y="114" text-anchor="end" font-size="12" font-weight="700" fill="#1e3a8a">${esc(p.altura_tri)}</text>
          <text x="224" y="68" text-anchor="start" font-size="12" font-weight="700" fill="#b91c1c">Altura prisma: ${esc(p.altura_prisma)}</text>
        </svg>`;
    }

    if (fig === "poligono_regular") {
      const n = Math.max(3, Number(p.lados || 5));
      const cx = 130;
      const cy = 92;
      const r = 64;
      const pts = [];
      for (let i = 0; i < n; i++) {
        const ang = -Math.PI / 2 + (i * 2 * Math.PI) / n;
        pts.push([cx + r * Math.cos(ang), cy + r * Math.sin(ang)]);
      }
      const poly = pts.map((pt) => `${pt[0].toFixed(1)},${pt[1].toFixed(1)}`).join(" ");
      const vertices = pts
        .map((pt) => `<circle cx="${pt[0].toFixed(1)}" cy="${pt[1].toFixed(1)}" r="3.8" fill="#1d4ed8" />`)
        .join("");
      return `
        <svg class="apoyo-svg" viewBox="0 0 260 185" style="max-width:260px;" role="img" aria-label="Polígono de ${n} lados">
          <polygon points="${poly}" fill="#dbeafe" fill-opacity="0.4" stroke="#2563eb" stroke-width="2.6" />
          ${vertices}
          <text x="130" y="176" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3a8a">${esc(p.leyenda || `Polígono de ${n} lados`)}</text>
        </svg>`;
    }

    if (fig === "reloj_analogo") {
      const h = Number(p.hora || 4);
      const m = Number(p.minutos || 15);
      const cx = 92;
      const cy = 92;
      const r = 74;
      const angMin = ((m / 60) * 360 - 90) * (Math.PI / 180);
      const angHora = (((h % 12) + m / 60) / 12 * 360 - 90) * (Math.PI / 180);
      const marcas = [];
      for (let i = 1; i <= 12; i++) {
        const a = ((i / 12) * 360 - 90) * (Math.PI / 180);
        const tx = cx + (r - 14) * Math.cos(a);
        const ty = cy + (r - 14) * Math.sin(a) + 4;
        marcas.push(`<text x="${tx.toFixed(1)}" y="${ty.toFixed(1)}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">${i}</text>`);
      }
      return `
        <svg class="apoyo-svg" viewBox="0 0 184 184" style="max-width:184px;" role="img" aria-label="Reloj análogo">
          <circle cx="${cx}" cy="${cy}" r="${r}" fill="#ffffff" stroke="#334155" stroke-width="3" />
          ${marcas.join("")}
          <line x1="${cx}" y1="${cy}" x2="${(cx + 38 * Math.cos(angHora)).toFixed(1)}" y2="${(cy + 38 * Math.sin(angHora)).toFixed(1)}" stroke="#1e293b" stroke-width="4.2" stroke-linecap="round" />
          <line x1="${cx}" y1="${cy}" x2="${(cx + 54 * Math.cos(angMin)).toFixed(1)}" y2="${(cy + 54 * Math.sin(angMin)).toFixed(1)}" stroke="#2563eb" stroke-width="2.6" stroke-linecap="round" />
          <circle cx="${cx}" cy="${cy}" r="4.5" fill="#dc2626" />
        </svg>`;
    }

    if (fig === "cilindro") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 280 185" style="max-width:280px;" role="img" aria-label="Cilindro con radio y altura">
          <ellipse cx="120" cy="44" rx="54" ry="16" fill="#bfdbfe" stroke="#2563eb" stroke-width="2.2" />
          <path d="M 66 44 L 66 138 A 54 16 0 0 0 174 138 L 174 44" fill="#dbeafe" fill-opacity="0.5" stroke="#2563eb" stroke-width="2.2" />
          <ellipse cx="120" cy="138" rx="54" ry="16" fill="none" stroke="#2563eb" stroke-width="1.6" stroke-dasharray="4 3" />
          <line x1="120" y1="44" x2="174" y2="44" stroke="#dc2626" stroke-width="2.2" />
          <circle cx="120" cy="44" r="3" fill="#dc2626" />
          <text x="148" y="36" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c">r = ${esc(p.radio)}</text>
          <text x="188" y="96" text-anchor="start" font-size="12" font-weight="700" fill="#1e3a8a">h = ${esc(p.altura)}</text>
        </svg>`;
    }

    if (fig === "angulo_complementario") {
      return `
        <svg class="apoyo-svg" viewBox="0 0 260 175" style="max-width:260px;" role="img" aria-label="Ángulos complementarios">
          <line x1="60" y1="142" x2="210" y2="142" stroke="#1e293b" stroke-width="2.6" />
          <line x1="60" y1="142" x2="60" y2="28" stroke="#1e293b" stroke-width="2.6" />
          <rect x="60" y="126" width="16" height="16" fill="none" stroke="#334155" stroke-width="1.8" />
          <line x1="60" y1="142" x2="168" y2="66" stroke="#2563eb" stroke-width="2.4" stroke-dasharray="5 3" />
          <text x="132" y="130" font-size="13" font-weight="700" fill="#1d4ed8">${esc(p.angulo_conocido)}</text>
          <text x="86" y="84" font-size="15" font-weight="800" fill="#b45309">${esc(p.angulo_incognita || "?")}</text>
        </svg>`;
    }

    return "";
  }

  function renderTablaDatos(p) {
    if (p.variante === "tabla_simple") {
      const colDest = p.columna_destacada;
      const headers = (p.encabezados || [])
        .map((h, i) => `<th class="${i === colDest ? "apoyo-incognita" : ""}">${esc(h)}</th>`)
        .join("");
      const body = (p.filas || [])
        .map((fila) => {
          const celdas = fila
            .map((v, i) => `<td class="${i === colDest ? "apoyo-incognita" : ""}">${esc(v)}</td>`)
            .join("");
          return `<tr>${celdas}</tr>`;
        })
        .join("");
      const leyenda = p.leyenda ? `<div class="apoyo-picto-leyenda" style="margin-top:0.45rem;">${esc(p.leyenda)}</div>` : "";
      return `<div><table class="apoyo-tabla"><thead><tr>${headers}</tr></thead><tbody>${body}</tbody></table>${leyenda}</div>`;
    }

    const filas = p.filas || [];
    const cols = p.columnas || [];
    const marca = esc(p.texto_celda || "•");
    const encabezados = cols.map((c) => `<th>${esc(c)}</th>`).join("");
    const cuerpo = filas
      .map((f) => {
        const celdas = cols.map(() => `<td class="apoyo-celda-combinacion">${marca}</td>`).join("");
        return `<tr><th>${esc(f)}</th>${celdas}</tr>`;
      })
      .join("");
    return `
      <table class="apoyo-tabla">
        <thead>
          <tr><th>${esc(p.titulo_filas || "")} \\ ${esc(p.titulo_columnas || "")}</th>${encabezados}</tr>
        </thead>
        <tbody>${cuerpo}</tbody>
      </table>`;
  }

  function renderGraficoDatos(p) {
    const variante = p.variante || "pictograma";

    if (variante === "pictograma") {
      const iconosMap = { arbol: "🌲", libro: "📘", boleto: "🎟️" };
      const icono = iconosMap[p.icono] || "📘";
      const filasHtml = (p.filas || [])
        .map((f) => {
          const iconos = Array.from(
            { length: Number(f.cantidad || 0) },
            () => `<span class="apoyo-icono-picto" aria-hidden="true">${icono}</span>`
          ).join("");
          return `
            <div class="apoyo-picto-fila">
              <span class="apoyo-picto-etiqueta">${esc(f.etiqueta)}</span>
              <div class="apoyo-picto-iconos" aria-label="${esc(f.etiqueta)}: ${Number(f.cantidad || 0)} dibujos">${iconos}</div>
            </div>`;
        })
        .join("");
      return `
        <div class="apoyo-pictograma">
          ${filasHtml}
          <div class="apoyo-picto-leyenda">${esc(p.leyenda || "")}</div>
        </div>`;
    }

    if (variante === "barras") {
      const barras = p.barras || [];
      const minY = Number(p.eje_min ?? 0);
      const maxY = Number(p.eje_max ?? 10);
      const pasoY = Number(p.paso_eje ?? 1);
      const ancho = 400;
      const alto = 200;
      const x0 = 56;
      const yTop = 20;
      const yBase = 160;
      const span = Math.max(1, maxY - minY);
      const yDe = (v) => yBase - ((v - minY) / span) * (yBase - yTop);
      const svg = [];

      for (let v = minY; v <= maxY; v += pasoY) {
        const y = yDe(v);
        svg.push(`<line x1="${x0}" y1="${y}" x2="${ancho - 20}" y2="${y}" stroke="${v === minY ? "#334155" : "#e2e8f0"}" stroke-width="${v === minY ? 2 : 1}" />`);
        svg.push(`<text x="${x0 - 8}" y="${y + 4}" text-anchor="end" font-size="11" font-weight="600" fill="#475569">${v}</text>`);
      }
      svg.push(`<line x1="${x0}" y1="${yTop}" x2="${x0}" y2="${yBase}" stroke="#334155" stroke-width="2" />`);
      if (p.etiqueta_y) {
        svg.push(`<text x="16" y="${(yTop + yBase) / 2}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155" transform="rotate(-90 16 ${(yTop + yBase) / 2})">${esc(p.etiqueta_y)}</text>`);
      }

      const anchoDisp = ancho - x0 - 30;
      const slot = anchoDisp / Math.max(1, barras.length);
      const wBarra = Math.min(54, slot * 0.56);
      barras.forEach((b, i) => {
        const x = x0 + 10 + i * slot + (slot - wBarra) / 2;
        const y = yDe(Number(b.valor || minY));
        const h = Math.max(2, yBase - y);
        const color = esc(b.color || "#2563eb");
        svg.push(`<rect x="${x}" y="${y}" width="${wBarra}" height="${h}" rx="3" fill="${color}" fill-opacity="0.78" stroke="${color}" stroke-width="1.5" />`);
        svg.push(`<text x="${x + wBarra / 2}" y="${yBase + 18}" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">${esc(b.etiqueta)}</text>`);
      });

      return `<svg class="apoyo-svg" viewBox="0 0 ${ancho} ${alto}" style="max-width:400px;" role="img" aria-label="Gráfico de barras">${svg.join("")}</svg>`;
    }

    if (variante === "linea") {
      const puntos = p.puntos || [];
      const minY = Number(p.eje_min ?? 0);
      const maxY = Number(p.eje_max ?? 24);
      const pasoY = Number(p.paso_eje ?? 2);
      const ancho = 400;
      const alto = 200;
      const x0 = 54;
      const yTop = 20;
      const yBase = 160;
      const span = Math.max(1, maxY - minY);
      const yDe = (v) => yBase - ((v - minY) / span) * (yBase - yTop);
      const svg = [];

      for (let v = minY; v <= maxY; v += pasoY) {
        const y = yDe(v);
        svg.push(`<line x1="${x0}" y1="${y}" x2="${ancho - 24}" y2="${y}" stroke="${v === minY ? "#334155" : "#e2e8f0"}" stroke-width="${v === minY ? 2 : 1}" />`);
        svg.push(`<text x="${x0 - 8}" y="${y + 4}" text-anchor="end" font-size="11" fill="#475569">${v}</text>`);
      }
      svg.push(`<line x1="${x0}" y1="${yTop}" x2="${x0}" y2="${yBase}" stroke="#334155" stroke-width="2" />`);
      if (p.etiqueta_y) {
        svg.push(`<text x="16" y="${(yTop + yBase) / 2}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155" transform="rotate(-90 16 ${(yTop + yBase) / 2})">${esc(p.etiqueta_y)}</text>`);
      }

      const pasoX = (ancho - x0 - 48) / Math.max(1, puntos.length - 1);
      const coords = puntos.map((pt, i) => ({
        x: x0 + 16 + i * pasoX,
        y: yDe(Number(pt.valor)),
        etiqueta: pt.etiqueta,
        valor: pt.valor,
      }));
      const poly = coords.map((c) => `${c.x.toFixed(1)},${c.y.toFixed(1)}`).join(" ");
      svg.push(`<polyline points="${poly}" fill="none" stroke="#2563eb" stroke-width="2.6" />`);
      coords.forEach((c) => {
        svg.push(`<circle cx="${c.x}" cy="${c.y}" r="4.5" fill="#2563eb" stroke="#ffffff" stroke-width="1.5" />`);
        svg.push(`<text x="${c.x}" y="${c.y - 9}" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3a8a">${esc(c.valor)}°</text>`);
        svg.push(`<text x="${c.x}" y="${yBase + 18}" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">${esc(c.etiqueta)}</text>`);
      });

      return `<svg class="apoyo-svg" viewBox="0 0 ${ancho} ${alto}" style="max-width:400px;" role="img" aria-label="Gráfico de línea">${svg.join("")}</svg>`;
    }

    if (variante === "puntos") {
      const series = p.series || [{ etiqueta: p.etiqueta || "", datos: p.datos || [], color: "#2563eb" }];
      const minX = Number(p.eje_min ?? 0);
      const maxX = Number(p.eje_max ?? 10);
      const span = Math.max(1, maxX - minX);
      const ancho = 440;
      const margenX = 40;
      const xDe = (v) => margenX + ((v - minX) / span) * (ancho - 2 * margenX);
      const altoSerie = 88;
      const altoTotal = series.length * altoSerie + 16;
      const svg = [];

      series.forEach((s, idx) => {
        const yBase = (idx + 1) * altoSerie - 18;
        const color = esc(s.color || "#2563eb");
        if (s.etiqueta) {
          svg.push(`<text x="${margenX}" y="${idx * altoSerie + 16}" font-size="12" font-weight="700" fill="#1e293b">${esc(s.etiqueta)}</text>`);
        }
        svg.push(`<line x1="${margenX - 10}" y1="${yBase}" x2="${ancho - margenX + 10}" y2="${yBase}" stroke="#334155" stroke-width="2" />`);
        for (let v = minX; v <= maxX; v++) {
          const x = xDe(v);
          svg.push(`<line x1="${x}" y1="${yBase - 4}" x2="${x}" y2="${yBase + 4}" stroke="#475569" stroke-width="1.4" />`);
          svg.push(`<text x="${x}" y="${yBase + 18}" text-anchor="middle" font-size="11" font-weight="600" fill="#334155">${v}</text>`);
        }
        const conteo = {};
        (s.datos || []).forEach((d) => {
          const k = Number(d);
          conteo[k] = (conteo[k] || 0) + 1;
          const x = xDe(k);
          const y = yBase - 11 - (conteo[k] - 1) * 13;
          svg.push(`<circle cx="${x}" cy="${y}" r="4.6" fill="${color}" stroke="#ffffff" stroke-width="1" />`);
        });
      });

      return `<svg class="apoyo-svg" viewBox="0 0 ${ancho} ${altoTotal}" style="max-width:440px;" role="img" aria-label="Diagrama de puntos">${svg.join("")}</svg>`;
    }

    if (variante === "circular") {
      const sectores = p.sectores || [];
      const cx = 92;
      const cy = 92;
      const r = 74;
      let anguloActual = -Math.PI / 2;
      const paths = [];
      const leyenda = [];

      sectores.forEach((s) => {
        const pct = Number(s.porcentaje || 0);
        const delta = (pct / 100) * Math.PI * 2;
        const x1 = cx + r * Math.cos(anguloActual);
        const y1 = cy + r * Math.sin(anguloActual);
        const anguloFin = anguloActual + delta;
        const x2 = cx + r * Math.cos(anguloFin);
        const y2 = cy + r * Math.sin(anguloFin);
        const arcoGrande = delta > Math.PI ? 1 : 0;
        const color = esc(s.color || "#2563eb");
        paths.push(
          `<path d="M ${cx} ${cy} L ${x1.toFixed(2)} ${y1.toFixed(2)} A ${r} ${r} 0 ${arcoGrande} 1 ${x2.toFixed(2)} ${y2.toFixed(2)} Z" fill="${color}" fill-opacity="0.82" stroke="#ffffff" stroke-width="2" />`
        );
        const angMedio = anguloActual + delta / 2;
        const tx = cx + r * 0.56 * Math.cos(angMedio);
        const ty = cy + r * 0.56 * Math.sin(angMedio);
        paths.push(
          `<text x="${tx.toFixed(1)}" y="${(ty + 4).toFixed(1)}" text-anchor="middle" font-size="12" font-weight="800" fill="#ffffff">${pct}%</text>`
        );
        leyenda.push(
          `<div class="apoyo-leyenda-item"><span class="apoyo-leyenda-color" style="background:${color};"></span><span>${esc(s.etiqueta)} (${pct}%)</span></div>`
        );
        anguloActual = anguloFin;
      });

      return `
        <div class="apoyo-circular-wrap">
          <svg class="apoyo-svg" viewBox="0 0 184 184" style="max-width:184px;" role="img" aria-label="Gráfico circular">${paths.join("")}</svg>
          <div class="apoyo-leyenda-lista">
            <div class="apoyo-leyenda-total">${esc(p.total_etiqueta || "")}</div>
            ${leyenda.join("")}
          </div>
        </div>`;
    }

    return "";
  }

  const RENDERIZADORES = {
    recta_numerica: renderRectaNumerica,
    bloques_valor_posicional: renderBloquesValorPosicional,
    grupos_concretos: renderGruposConcretos,
    modelo_fraccion: renderModeloFraccion,
    balanza_igualdad: renderBalanzaIgualdad,
    patron_secuencia: renderPatronSecuencia,
    cuadricula_plano: renderCuadriculaPlano,
    figura_geometrica: renderFiguraGeometrica,
    tabla_datos: renderTablaDatos,
    grafico_datos: renderGraficoDatos,
  };

  function renderizarApoyoHtml(apoyo) {
    if (!apoyo || !apoyo.tipo_componente) {
      return "";
    }
    const fn = RENDERIZADORES[apoyo.tipo_componente];
    if (typeof fn !== "function") {
      return "";
    }
    const cuerpoVisual = fn(apoyo.parametros || {});
    return `
      <div class="apoyo-contenido">
        <div class="apoyo-cabecera">
          <strong>${esc(apoyo.titulo || "Apoyo visual")}</strong>
        </div>
        <p class="apoyo-orientacion">${esc(apoyo.orientacion || "")}</p>
        <div class="apoyo-lienzo">${cuerpoVisual}</div>
      </div>`;
  }

  global.SigraApoyosPedagogicos = {
    renderizarApoyoHtml: renderizarApoyoHtml,
    tiposSoportados: Object.keys(RENDERIZADORES),
  };
})(window);
