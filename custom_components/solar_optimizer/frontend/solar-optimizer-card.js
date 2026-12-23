const TRANSLATIONS = {
  fr: {
    disabled: 'Désactivé',
    active: 'Actif',
    waiting: 'Attente',
    inactive: 'Inactif',
    manual: 'Manuel',
    usable: 'Utilisable',
    waitingIndicator: 'En attente',
    offpeakForced: 'HC forcées',
    priority: 'Priorité',
    enableTitle: 'Activer/Désactiver la gestion par l\'algorithme',
    stopManually: 'Arrêter manuellement',
    startManually: 'Démarrer manuellement',
    stop: 'Stop',
    start: 'Start',
    nextAvailable: 'Prochaine dispo',
    powerAvailable: 'Dispo puissance',
    offpeakHours: 'Heures creuses',
    batterySocThreshold: 'Seuil SOC batterie',
    onTime: 'Temps marche',
    resetTitle: 'Remettre à zéro le temps de marche',
    reset: 'Reset',
    timedDurationSelect: 'Durée forcée',
    timedRemaining: 'Reste',
    timedDuration1h: '1h',
    timedDuration4h: '4h',
    timedDuration12h: '12h',
    timedDuration24h: '24h',
    expand: 'Déplier',
    collapse: 'Plier',
    expandAll: 'Tout déplier',
    collapseAll: 'Tout plier',
    managedDevices: 'Appareils Gérés',
    noDevices: 'Aucun appareil géré trouvé.',
    requiredPower: 'Puissance requise',
    smoothedProduction: 'Production lissée',
    netConsumption: 'Consommation nette',
    batterySoc: 'SOC Batterie',
    totalOptimized: 'Total Optimisé',
    algoObjective: 'Objectif Algo',
    availableNow: 'Disponible immédiatement',
    historyBar: 'Historique d\'activation',
    powerHistory: 'Puissance courante',
    editorHistoryHours: 'Durée de l\'historique (heures)',
    editorAutoConfig: 'Cette carte est configurée de façon automatique.',
    editorDesc: 'Elle scanne et agrège automatiquement les mesures de l\'algorithme ainsi que tous vos commutateurs et entités de priorité commençant par <code>solar_optimizer</code>.',
    editorNote: 'La carte détecte automatiquement les appareils. L\'ordre ci-dessous est conservé pour cette carte. Pour configurer <code>secondary_info</code>, utilisez le YAML.',
    editorDeviceOrder: 'Ordre des appareils',
    editorDeviceOrderDesc: 'Glissez-déposez les appareils ou utilisez les boutons haut/bas. Les nouveaux appareils apparaîtront à la fin.',
    editorMoveUp: 'Monter l\'appareil',
    editorMoveDown: 'Descendre l\'appareil',
    editorSecondaryInfoDesc: 'Configurez <code>secondary_info</code> en YAML pour afficher des informations personnalisées par appareil (avec <code>states()</code> ou <code>state_attr()</code>) :',
    editorSecondaryInfoYamlOnly: 'Exemple indicatif uniquement : ce bloc ne se modifie pas dans l\'éditeur visuel.',
    respectManualChanges: 'Respecter les changements manuels',
    editorShowRespect: 'Afficher « Respecter les changements manuels » dans chaque équipement',
    cardDescription: 'Carte interactive pour contrôler et suivre les appareils gérés par le planificateur de charges Solar Optimizer.',
  },
  en: {
    disabled: 'Disabled',
    active: 'Active',
    waiting: 'Waiting',
    inactive: 'Inactive',
    manual: 'Manual',
    usable: 'Usable',
    waitingIndicator: 'Waiting',
    offpeakForced: 'Off-peak forced',
    priority: 'Priority',
    enableTitle: 'Enable/Disable algorithm management',
    stopManually: 'Stop manually',
    startManually: 'Start manually',
    stop: 'Stop',
    start: 'Start',
    nextAvailable: 'Next available',
    powerAvailable: 'Power available',
    offpeakHours: 'Off-peak hours',
    batterySocThreshold: 'Battery SOC threshold',
    onTime: 'On time',
    resetTitle: 'Reset on-time counter',
    reset: 'Reset',
    timedDurationSelect: 'Forced duration',
    timedRemaining: 'Remaining',
    timedDuration1h: '1h',
    timedDuration4h: '4h',
    timedDuration12h: '12h',
    timedDuration24h: '24h',
    expand: 'Expand',
    collapse: 'Collapse',
    expandAll: 'Expand all',
    collapseAll: 'Collapse all',
    managedDevices: 'Managed Devices',
    noDevices: 'No managed device found.',
    requiredPower: 'Required power',
    smoothedProduction: 'Smoothed production',
    netConsumption: 'Net consumption',
    batterySoc: 'Battery SOC',
    totalOptimized: 'Total optimized',
    algoObjective: 'Algo objective',
    availableNow: 'Available immediately',
    historyBar: 'Activation history',
    powerHistory: 'Current power',
    editorHistoryHours: 'History duration (hours)',
    editorAutoConfig: 'This card is automatically configured.',
    editorDesc: 'It automatically scans and aggregates algorithm measurements and all your switches and priority entities starting with <code>solar_optimizer</code>.',
    editorNote: 'The card automatically discovers devices. The order below is saved for this card. Configure <code>secondary_info</code> in YAML.',
    editorDeviceOrder: 'Device order',
    editorDeviceOrderDesc: 'Drag and drop devices or use the up/down buttons. New devices will appear at the end.',
    editorMoveUp: 'Move device up',
    editorMoveDown: 'Move device down',
    editorSecondaryInfoDesc: 'Configure <code>secondary_info</code> in YAML to display custom per-device information (using <code>states()</code> or <code>state_attr()</code>):',
    editorSecondaryInfoYamlOnly: 'Example only: this block cannot be edited in the visual editor.',
    respectManualChanges: 'Respect manual changes',
    editorShowRespect: 'Show "Respect manual changes" in each device',
    cardDescription: 'Interactive card to control and monitor devices managed by the Solar Optimizer load scheduler.',
  },
  es: {
    disabled: 'Desactivado',
    active: 'Activo',
    waiting: 'En espera',
    inactive: 'Inactivo',
    manual: 'Manual',
    usable: 'Disponible',
    waitingIndicator: 'En espera',
    offpeakForced: 'Tarifa reducida forzada',
    priority: 'Prioridad',
    enableTitle: 'Activar/desactivar la gestión por el algoritmo',
    stopManually: 'Detener manualmente',
    startManually: 'Iniciar manualmente',
    stop: 'Detener',
    start: 'Iniciar',
    nextAvailable: 'Próxima disponibilidad',
    powerAvailable: 'Cambio de potencia disponible',
    offpeakHours: 'Tarifa reducida',
    batterySocThreshold: 'Umbral de batería',
    onTime: 'Tiempo encendido',
    resetTitle: 'Reiniciar el contador de tiempo encendido',
    reset: 'Reiniciar',
    timedDurationSelect: 'Duración forzada',
    timedRemaining: 'Restante',
    timedDuration1h: '1h',
    timedDuration4h: '4h',
    timedDuration12h: '12h',
    timedDuration24h: '24h',
    expand: 'Expandir',
    collapse: 'Contraer',
    expandAll: 'Expandir todo',
    collapseAll: 'Contraer todo',
    managedDevices: 'Dispositivos gestionados',
    noDevices: 'No se encontró ningún dispositivo gestionado.',
    requiredPower: 'Potencia solicitada',
    smoothedProduction: 'Producción suavizada',
    netConsumption: 'Consumo neto',
    batterySoc: 'Carga de batería',
    totalOptimized: 'Total optimizado',
    algoObjective: 'Objetivo del algoritmo',
    availableNow: 'Disponible ahora',
    historyBar: 'Historial de activación',
    powerHistory: 'Potencia',
    editorHistoryHours: 'Duración del historial (horas)',
    editorAutoConfig: 'Esta tarjeta se configura automáticamente.',
    editorDesc: 'Detecta y agrupa automáticamente las medidas del algoritmo y todos los switches y entidades de prioridad que empiezan con <code>solar_optimizer</code>.',
    editorNote: 'La tarjeta detecta los dispositivos automáticamente. El orden siguiente se guarda para esta tarjeta. Configura <code>secondary_info</code> en YAML.',
    editorDeviceOrder: 'Orden de los dispositivos',
    editorDeviceOrderDesc: 'Arrastra y suelta los dispositivos o usa los botones arriba/abajo. Los nuevos dispositivos aparecerán al final.',
    editorMoveUp: 'Subir dispositivo',
    editorMoveDown: 'Bajar dispositivo',
    editorSecondaryInfoDesc: 'Configura <code>secondary_info</code> en YAML para mostrar información personalizada por dispositivo (con <code>states()</code> o <code>state_attr()</code>):',
    editorSecondaryInfoYamlOnly: 'Solo es un ejemplo: este bloque no se puede editar en el editor visual.',
    respectManualChanges: 'Respetar cambios manuales',
    editorShowRespect: 'Mostrar "Respetar cambios manuales" en cada dispositivo',
    cardDescription: 'Tarjeta interactiva para controlar y seguir los dispositivos gestionados por el planificador de cargas Solar Optimizer.',
  }
};

// Traduction selon la langue de HA (fr, es, sinon en), avec repli sur l'anglais par clé
const translator = (lang) => {
  const table = TRANSLATIONS[(lang || 'en').slice(0, 2).toLowerCase()] || TRANSLATIONS.en;
  return (key) => table[key] || TRANSLATIONS.en[key] || key;
};

class SolarOptimizerCard extends HTMLElement {
  set hass(hass) {
    this._hass = hass;
    this.style.display = "block";
    this.style.width = "100%";
    if (!this.content) {
      this.innerHTML = `
        <style>
          solar-optimizer-card {
            display: block !important;
            width: 100% !important;
          }
          solar-optimizer-card ha-card {
            display: block;
            width: 100%;
            box-sizing: border-box;
          }
          solar-optimizer-card .so-card-body {
            display: block;
            padding: 16px;
            color: var(--primary-text-color);
            width: 100%;
            box-sizing: border-box;
          }
          solar-optimizer-card .so-grid-stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
            gap: 12px;
            margin-bottom: 16px;
          }
          solar-optimizer-card .so-stat-box {
            min-width: 0;
            background-color: var(--card-background-color, var(--paper-card-background-color, #fff));
            border: 1px solid var(--divider-color, #e0e0e0);
            border-radius: 8px;
            padding: 10px;
            box-shadow: var(--ha-card-box-shadow, none);
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
          }
          solar-optimizer-card .so-stat-title {
            font-size: 0.85em;
            color: var(--secondary-text-color);
            margin-bottom: 4px;
            overflow-wrap: anywhere;
          }
          solar-optimizer-card .so-stat-value {
            font-size: 1.25em;
            font-weight: bold;
            color: var(--primary-color);
            overflow-wrap: anywhere;
          }
          solar-optimizer-card .so-device-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
          }
          solar-optimizer-card .so-device-card {
            min-width: 0;
            background-color: var(--card-background-color, var(--paper-card-background-color, #fff));
            border: 1px solid var(--divider-color, #e0e0e0);
            border-radius: 8px;
            padding: 12px;
            display: flex;
            flex-direction: column;
            gap: 8px;
            box-shadow: var(--ha-card-box-shadow, 0 2px 6px rgba(0,0,0,0.10));
            border-left-width: 4px;
            border-left-style: solid;
          }
          solar-optimizer-card .so-device-card-active {
            border-left-color: var(--success-color, #4caf50);
            background-color: color-mix(in srgb, var(--success-color, #4caf50) 5%, var(--card-background-color, #fff));
          }
          solar-optimizer-card .so-device-card-waiting {
            border-left-color: var(--warning-color, #ff9800);
            background-color: color-mix(in srgb, var(--warning-color, #ff9800) 5%, var(--card-background-color, #fff));
          }
          solar-optimizer-card .so-device-card-disabled {
            background-color: color-mix(in srgb, var(--disabled-text-color, #9e9e9e) 5%, var(--card-background-color, #fff));
          }
          solar-optimizer-card .so-device-card-inactive {
            border-left-color: var(--divider-color, #e0e0e0);
          }
          solar-optimizer-card .so-device-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            min-width: 0;
            gap: 8px;
          }
          solar-optimizer-card .so-device-identity {
            display: flex;
            align-items: center;
            gap: 6px;
            min-width: 0;
          }
          solar-optimizer-card .so-device-name {
            min-width: 0;
            font-weight: bold;
            font-size: 1.05em;
            margin-right: 8px;
            overflow-wrap: anywhere;
          }
          solar-optimizer-card .so-device-meta {
            display: flex;
            justify-content: space-between;
            font-size: 0.85em;
            color: var(--secondary-text-color);
            flex-wrap: wrap;
            gap: 8px;
          }
          solar-optimizer-card .so-badge {
            border-radius: 4px;
            padding: 2px 6px;
            font-size: 0.75em;
            font-weight: bold;
            text-transform: uppercase;
            display: inline-block;
            vertical-align: middle;
          }
          solar-optimizer-card .so-badge-active {
            background-color: var(--success-color, #4caf50);
            color: white;
          }
          solar-optimizer-card .so-badge-inactive {
            background-color: var(--disabled-text-color, #9e9e9e);
            color: white;
          }
          solar-optimizer-card .so-badge-waiting {
            background-color: var(--warning-color, #ff9800);
            color: white;
          }
          solar-optimizer-card .so-badge-manual {
            background-color: #f59e0b;
            color: white;
          }
          solar-optimizer-card .so-indicators {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-top: 6px;
          }
          solar-optimizer-card .so-indicator {
            display: flex;
            align-items: center;
            gap: 4px;
            font-size: 0.8em;
            padding: 3px 8px;
            border-radius: 12px;
            border: 1px solid transparent;
          }
          solar-optimizer-card .so-indicator-true {
            background-color: rgba(76, 175, 80, 0.15);
            border-color: var(--success-color, #4caf50);
            color: var(--success-color, #4caf50);
          }
          solar-optimizer-card .so-indicator-false {
            background-color: var(--secondary-background-color, #f5f5f5);
            border-color: var(--divider-color, #ccc);
            color: var(--disabled-text-color, #9e9e9e);
          }
          solar-optimizer-card .so-info-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 4px 12px;
            font-size: 0.85em;
            color: var(--secondary-text-color);
            margin-top: 6px;
          }
          solar-optimizer-card .so-info-item {
            display: flex;
            flex-direction: column;
            min-width: 0;
          }
          solar-optimizer-card .so-info-label {
            font-size: 0.85em;
            color: var(--secondary-text-color);
            min-width: 0;
            overflow-wrap: anywhere;
          }
          solar-optimizer-card .so-info-value {
            font-weight: 500;
            color: var(--primary-text-color);
            min-width: 0;
            overflow-wrap: anywhere;
          }
          solar-optimizer-card .so-actions {
            display: flex;
            align-items: center;
            gap: 8px;
            min-width: 0;
          }
          solar-optimizer-card .so-btn {
            max-width: 100%;
            border: none;
            border-radius: 4px;
            padding: 4px 10px;
            font-size: 0.8em;
            font-weight: bold;
            cursor: pointer;
            text-transform: uppercase;
            line-height: 1.5;
          }
          solar-optimizer-card .so-btn-start {
            background-color: var(--success-color, #4caf50);
            color: white;
          }
          solar-optimizer-card .so-btn-stop {
            background-color: var(--error-color, #f44336);
            color: white;
          }
          solar-optimizer-card .so-btn-reset {
            background-color: transparent;
            color: var(--secondary-text-color);
            border: 1px solid var(--divider-color, #ccc);
          }
          solar-optimizer-card .so-duration-select {
            background: var(--card-background-color, #fff);
            color: var(--primary-text-color);
            border: 1px solid var(--divider-color, #ccc);
            border-radius: 4px;
            padding: 2px 4px;
            font-size: 0.8em;
            cursor: pointer;
            max-width: 72px;
          }
          solar-optimizer-card .so-timed-remaining {
            max-width: 100%;
            font-size: 0.78em;
            font-weight: bold;
            color: var(--warning-color, #ff9800);
            border: 1px solid var(--warning-color, #ff9800);
            border-radius: 4px;
            padding: 2px 7px;
            white-space: nowrap;
            background: color-mix(in srgb, var(--warning-color, #ff9800) 12%, var(--card-background-color, #fff));
          }
          solar-optimizer-card .so-power-bar-container {
            background-color: var(--secondary-background-color, #f5f5f5);
            border-radius: 4px;
            height: 8px;
            width: 100%;
            overflow: hidden;
            position: relative;
            margin-top: 4px;
          }
          solar-optimizer-card .so-power-bar {
            background-color: var(--primary-color);
            height: 100%;
            transition: width 0.3s ease;
          }
          solar-optimizer-card .so-power-bar-over {
            background-color: var(--warning-color, #ff9800);
          }
          solar-optimizer-card .so-power-bar-budget {
            position: absolute;
            top: 0;
            bottom: 0;
            width: 2px;
            background-color: var(--primary-text-color);
          }
          solar-optimizer-card .so-priority-control {
            display: flex;
            align-items: center;
            gap: 6px;
            font-size: 0.85em;
            min-width: 0;
          }
          solar-optimizer-card .so-priority-select {
            max-width: 100%;
            background: var(--card-background-color, #fff);
            color: var(--primary-text-color);
            border: 1px solid var(--divider-color, #ccc);
            border-radius: 4px;
            padding: 2px 4px;
            cursor: pointer;
          }
          solar-optimizer-card .so-collapse-btn {
            background: none;
            border: none;
            cursor: pointer;
            color: var(--secondary-text-color);
            padding: 2px 4px;
            display: flex;
            align-items: center;
            transition: transform 0.2s ease;
          }
          solar-optimizer-card .so-collapse-btn.collapsed {
            transform: rotate(-90deg);
          }
          solar-optimizer-card .so-device-details {
            display: flex;
            flex-direction: column;
            gap: 8px;
            min-width: 0;
          }
          solar-optimizer-card .so-device-details.hidden {
            display: none;
          }
          solar-optimizer-card .so-history-bar-wrapper {
            margin-top: 6px;
          }
          solar-optimizer-card .so-history-bar-container {
            display: flex;
            background-color: var(--secondary-background-color, #e0e0e0);
            border-radius: 4px;
            height: 8px;
            width: 100%;
            overflow: hidden;
          }
          solar-optimizer-card .so-history-segment-on {
            background-color: var(--history-state-on-color, #fdd835);
            height: 100%;
            flex-shrink: 0;
          }
          solar-optimizer-card .so-history-segment-off {
            background-color: var(--secondary-background-color, #e0e0e0);
            height: 100%;
            flex-shrink: 0;
          }
          solar-optimizer-card .so-history-bar-label {
            font-size: 0.72em;
            color: var(--secondary-text-color);
            margin-top: 2px;
            text-align: right;
            opacity: 0.8;
          }
          solar-optimizer-card .so-power-history-svg {
            display: block;
            width: 100%;
            height: 40px;
            border-radius: 4px;
            overflow: hidden;
          }
          solar-optimizer-card .so-secondary-info {
            font-size: 0.82em;
            color: var(--secondary-text-color);
            background-color: var(--secondary-background-color, #f5f5f5);
            border-radius: 6px;
            padding: 4px 8px;
            display: flex;
            align-items: center;
            gap: 6px;
            min-width: 0;
          }
          solar-optimizer-card .so-secondary-info > span {
            min-width: 0;
            overflow-wrap: anywhere;
          }
          solar-optimizer-card .so-device-power-row {
            display: flex;
            align-items: center;
            gap: 8px;
            min-width: 0;
            font-size: 0.85em;
            color: var(--secondary-text-color);
            padding: 0 4px;
          }
          solar-optimizer-card .so-device-power-row > span {
            flex: 0 1 auto;
            min-width: 0;
            overflow-wrap: anywhere;
          }
          solar-optimizer-card .so-device-power-row .so-power-bar-container {
            flex: 1 1 120px;
            min-width: 0;
            margin-top: 0;
          }
          solar-optimizer-card .so-device-detail-footer {
            display: flex;
            gap: 12px;
            align-items: flex-start;
            margin-top: 6px;
            min-width: 0;
          }
          solar-optimizer-card .so-device-detail-history {
            flex: 1 1 240px;
            min-width: 0;
          }
          solar-optimizer-card .so-device-detail-controls {
            display: flex;
            flex-direction: column;
            align-items: flex-end;
            gap: 6px;
            flex: 0 1 auto;
            min-width: 0;
          }
          @media (max-width: 599px) {
            solar-optimizer-card .so-device-header {
              flex-direction: column;
              align-items: stretch;
            }
            solar-optimizer-card .so-device-identity {
              flex-basis: auto;
              width: 100%;
            }
            solar-optimizer-card .so-actions {
              width: 100%;
              justify-content: flex-start;
            }
            solar-optimizer-card .so-device-detail-footer {
              flex-direction: column;
            }
            solar-optimizer-card .so-device-detail-history {
              width: 100%;
              flex-basis: auto;
            }
            solar-optimizer-card .so-device-detail-controls {
              width: 100%;
              flex-direction: row;
              flex-wrap: wrap;
              align-items: center;
              justify-content: flex-start;
            }
          }
          @media (max-width: 359px) {
            solar-optimizer-card .so-device-power-row {
              flex-wrap: wrap;
            }
            solar-optimizer-card .so-device-power-row .so-power-bar-container {
              flex-basis: 100%;
            }
          }
        </style>
        <ha-card header="Solar Optimizer">
          <div class="so-card-body" id="content" style="display:block;width:100%;box-sizing:border-box;padding:16px;"></div>
        </ha-card>
      `;
      this.content = this.querySelector("#content");

      // Garde contre les rebuilds DOM pendant une interaction utilisateur (select ouvert, champ saisi…)
      // Les listeners sont attachés UNE seule fois sur this.content qui survit aux rebuilds innerHTML.
      this.content.addEventListener('focusin', (e) => {
        if (e.target.matches('select, input')) this._userInteracting = true;
      });
      this.content.addEventListener('focusout', (e) => {
        if (e.target.matches('select, input')) {
          this._userInteracting = false;
          // Relancer un rebuild différé maintenant que l'interaction est terminée
          if (this._updateTimer) clearTimeout(this._updateTimer);
          this._updateTimer = setTimeout(() => this.updateCard(), 100);
        }
      });

      // Pas de rebuild entre l'appui et le relâchement d'un bouton : si le bouton est
      // remplacé pendant le clic, le navigateur n'émet pas l'événement click.
      this.content.addEventListener('pointerdown', () => { this._pointerDown = true; });
      const pointerReleased = () => {
        if (!this._pointerDown) return;
        this._pointerDown = false;
        if (this._updateTimer) clearTimeout(this._updateTimer);
        this._updateTimer = setTimeout(() => this.updateCard(), 100);
      };
      window.addEventListener('pointerup', pointerReleased);
      window.addEventListener('pointercancel', pointerReleased);
    }

    // Debounce pour éviter les rebuilds DOM pendant un clic (race condition avec HA)
    if (this._updateTimer) clearTimeout(this._updateTimer);
    this._updateTimer = setTimeout(() => this.updateCard(), 50);
  }

  updateCard() {
    if (!this._hass || !this.content) return;

    // Ne pas reconstruire le DOM si l'utilisateur interagit (select ouvert, input en cours de saisie)
    if (this._userInteracting || this._pointerDown) return;

    if (!this._collapsedDevices) this._collapsedDevices = {};

    const lang = this._hass.locale?.language;
    const t = translator(lang);

    // Formate une date ISO en heure locale avec secondes
    // Si la date est dans le passé, retourne le texte de disponibilité immédiate
    const formatAvailability = (dateStr) => {
      if (!dateStr) return t('availableNow');
      const date = new Date(dateStr);
      if (date <= new Date()) return t('availableNow');
      return date.toLocaleTimeString(lang, { hour: '2-digit', minute: '2-digit', second: '2-digit' });
    };

    // Recherche robuste d'un sensor SO central : essai direct, puis avec préfixe,
    // puis scan des states (gère les entity_id générés par HA avec préfixe d'instance)
    const getSoState = (idx) => {
      if (this._hass.states[`sensor.${idx}`])
        return this._hass.states[`sensor.${idx}`].state;
      if (this._hass.states[`sensor.solar_optimizer_${idx}`])
        return this._hass.states[`sensor.solar_optimizer_${idx}`].state;
      const found = Object.keys(this._hass.states).find(k =>
        k.startsWith('sensor.') && k.includes('solar_optimizer') && k.endsWith(`_${idx}`)
      );
      return found ? this._hass.states[found].state : 'N/A';
    };

    // Récupérer les entités centrales
    const bestObjective = getSoState('best_objective');
    const totalPower = getSoState('total_power');
    const powerProduction = getSoState('power_production');
    const powerConsumption = getSoState('power_consumption');
    const batterySoc = getSoState('battery_soc');

    // Récupérer la liste des switch (les Managed Devices) de solar_optimizer
    const devicesSwitches = Object.keys(this._hass.states).filter(key =>
      key.startsWith("switch.solar_optimizer_") && !key.startsWith("switch.solar_optimizer_enable_")
    );
    const configuredDeviceOrder = Array.isArray(this._config?.device_order) ? this._config.device_order : [];
    const deviceOrderIndex = new Map();
    configuredDeviceOrder.forEach((deviceId, index) => {
      if (!deviceOrderIndex.has(deviceId)) deviceOrderIndex.set(deviceId, index);
    });
    devicesSwitches.sort((a, b) => {
      const aOrder = deviceOrderIndex.get(a.replace("switch.solar_optimizer_", ""));
      const bOrder = deviceOrderIndex.get(b.replace("switch.solar_optimizer_", ""));
      if (aOrder === undefined && bOrder === undefined) return 0;
      if (aOrder === undefined) return 1;
      if (bOrder === undefined) return -1;
      return aOrder - bOrder;
    });

    // État global : tous pliés ?
    const allCollapsed = devicesSwitches.length > 0 && devicesSwitches.every(k => {
      const id = k.replace("switch.solar_optimizer_", "");
      return this._collapsedDevices[id] !== false;
    });

    let devicesHtml = "";

    devicesSwitches.forEach(switchKey => {
      const switchStateObj = this._hass.states[switchKey];
      if (!switchStateObj) return;

      const deviceId = switchKey.replace("switch.solar_optimizer_", "");
      const attrs = switchStateObj.attributes;

      const isEnabledObj = this._hass.states[`switch.enable_solar_optimizer_${deviceId}`];
      const isEnabled = isEnabledObj ? (isEnabledObj.state === "on") : (attrs.is_enabled !== false);
      const isActive = switchStateObj.state === "on";
      const isWaiting = attrs.is_waiting === true;
      const isUsable = attrs.is_usable === true;

      const todayOnTimeSensor = this._hass.states[`sensor.on_time_today_solar_optimizer_${deviceId}`];
      const todayOnTime = todayOnTimeSensor ? todayOnTimeSensor.state : "0";
      const sensorAttrs = todayOnTimeSensor ? todayOnTimeSensor.attributes : {};
      const todayOnTimeHms = sensorAttrs.on_time_hms || todayOnTime;
      const maxOnTimeHms = sensorAttrs.max_on_time_hms || null;
      const shouldBeOForcedOffpeak = sensorAttrs.should_be_forced_offpeak === true;
      const offpeakTime = sensorAttrs.offpeak_time || null;

      // -1 est la sentinelle backend signifiant "puissance non configurable" : on le traite comme 0
      const powerMin = (attrs.power_min != null && attrs.power_min >= 0) ? attrs.power_min : 0;
      const powerMax = attrs.power_max || 0;
      // Si l'équipement est éteint, on force la puissance affichée à 0
      // pour éviter qu'une valeur résiduelle dans les attributs ne remplisse la barre
      // Capteur de puissance mesurée (optionnel, affichage seulement) : prioritaire sur l'estimation
      const measuredId = attrs.measured_power_entity_id || null;
      const measuredPower = measuredId ? this._powerW(this._hass.states[measuredId]) : null;
      // Sans mesure : budget configuré (power_max) pour un on/off, puissance courante pour un variable
      const plannedPower = attrs.can_change_power ? (attrs.current_power || 0) : powerMax;
      const currentPower = measuredPower != null ? Math.round(measuredPower) : (isActive ? plannedPower : 0);
      const overBudget = powerMax > 0 && currentPower > powerMax;
      const requestedPower = attrs.requested_power || 0;

      // Priorité
      const prioritySelectKey = `select.solar_optimizer_priority_${deviceId}`;
      const priorityStateObj = this._hass.states[prioritySelectKey];
      const currentPriority = priorityStateObj ? priorityStateObj.state : "";
      const priorityOptions = priorityStateObj && priorityStateObj.attributes.options
        ? priorityStateObj.attributes.options
        : [];

      // Calcul du pourcentage de la barre de puissance (clampé entre 0 et 100)
      // Si currentPower est 0, on force la barre à 0 même si power_min est négatif
      const totalRange = powerMax - powerMin;
      const rawPercent = (currentPower > 0 && totalRange > 0) ? ((currentPower - powerMin) / totalRange) * 100 : (currentPower > 0 ? 100 : 0);
      const powerPercent = currentPower <= 0 ? 0 : Math.min(100, Math.max(0, Math.round(rawPercent)));
      // Au-delà du budget : barre pleine orange + repère à la position du budget
      const budgetMarkPercent = overBudget ? Math.round(((powerMax - powerMin) / (currentPower - powerMin)) * 100) : null;

      let statusBadge = "";
      if (!isEnabled && isActive) {
        statusBadge = `<span class="so-badge so-badge-manual">${t('manual')}</span>`;
      } else if (!isEnabled) {
        statusBadge = `<span class="so-badge so-badge-inactive">${t('disabled')}</span>`;
      } else if (isActive) {
        statusBadge = `<span class="so-badge so-badge-active">${t('active')}</span>`;
      } else if (isWaiting) {
        statusBadge = `<span class="so-badge so-badge-waiting">${t('waiting')}</span>`;
      } else {
        statusBadge = `<span class="so-badge so-badge-inactive">${t('inactive')}</span>`;
      }

      // Informations secondaires configurées par l'utilisateur
      const secondaryInfoTemplate = this._config?.secondary_info?.[deviceId] || null;
      const secondaryInfoValue = secondaryInfoTemplate ? this._evaluateTemplate(secondaryInfoTemplate) : null;
      const secondaryInfoHtml = secondaryInfoValue
        ? `<div class="so-secondary-info">
            <ha-icon icon="mdi:information-outline" style="--mdi-icon-size: 14px; flex-shrink:0;"></ha-icon>
            <span>${secondaryInfoValue}</span>
          </div>`
        : '';

      // Indicateurs booléens
      const indicatorsHtml = `
        <div class="so-indicators">
          <span class="so-indicator ${isUsable ? 'so-indicator-true' : 'so-indicator-false'}">
            <ha-icon icon="${isUsable ? 'mdi:check-circle' : 'mdi:cancel'}" style="--mdi-icon-size: 14px;"></ha-icon>
            ${t('usable')}
          </span>
          <span class="so-indicator ${isWaiting ? 'so-indicator-true' : 'so-indicator-false'}">
            <ha-icon icon="${isWaiting ? 'mdi:timer-sand' : 'mdi:timer-sand-empty'}" style="--mdi-icon-size: 14px;"></ha-icon>
            ${t('waitingIndicator')}
          </span>
          <span class="so-indicator ${shouldBeOForcedOffpeak ? 'so-indicator-true' : 'so-indicator-false'}">
            <ha-icon icon="${shouldBeOForcedOffpeak ? 'mdi:weather-night' : 'mdi:weather-night'}" style="--mdi-icon-size: 14px;"></ha-icon>
            ${t('offpeakForced')}
          </span>
        </div>
      `;

      // Construction des sélections d'options de priorité
      let prioritySelectHtml = "";
      if (priorityStateObj) {
        prioritySelectHtml = `
          <div class="so-priority-control">
            <span>${t('priority')}:</span>
            <select class="so-priority-select" data-entity-id="${prioritySelectKey}">
              ${priorityOptions.map(opt => `
                <option value="${opt}" ${opt === currentPriority ? "selected" : ""}>${opt}</option>
              `).join("")}
            </select>
          </div>
        `;
      }

      // Bouton enable/disable
      const enableEntityKey = `switch.enable_solar_optimizer_${deviceId}`;
      const switchToggleHtml = `
        <ha-switch
          class="device-toggle"
          data-entity-id="${enableEntityKey}"
          title="${t('enableTitle')}"
        ></ha-switch>
      `;

      // Switch "Respect manual changes" (option de la carte, masqué par défaut). Même
      // classe que le toggle enable : synchronisation et clic sont déjà gérés.
      const respectEntityKey = `switch.respect_manual_changes_solar_optimizer_${deviceId}`;
      const respectHtml = (this._config?.show_respect_manual_changes && this._hass.states[respectEntityKey]) ? `
        <div style="display:flex; align-items:center; gap:8px; margin-top:6px; font-size:0.85em;">
          <ha-switch class="device-toggle" data-entity-id="${respectEntityKey}" title="${t('respectManualChanges')}"></ha-switch>
          <span>${t('respectManualChanges')}</span>
        </div>` : '';

      // Timed activation: forced_end_time depuis les attributs du switch
      const forcedEndTimeStr = attrs.forced_end_time || null;
      const forcedEndTime = forcedEndTimeStr ? new Date(forcedEndTimeStr) : null;
      const isForcedActive = forcedEndTime && forcedEndTime > new Date();

      // Calcul du temps restant (affiché si activation forcée en cours)
      const formatRemaining = (endTime) => {
        const diffMs = endTime - new Date();
        if (diffMs <= 0) return '0 min';
        const diffMin = Math.ceil(diffMs / 60000);
        if (diffMin < 60) return `${diffMin} min`;
        const h = Math.floor(diffMin / 60);
        const m = diffMin % 60;
        return m > 0 ? `${h}h ${m}min` : `${h}h`;
      };

      // Sélecteur de durée ou badge temps restant
      const storedDuration = (this._selectedDurations && this._selectedDurations[deviceId]) || "";
      const durationSelectorHtml = isForcedActive
        ? `<span class="so-timed-remaining" title="${t('timedRemaining')}">${formatRemaining(forcedEndTime)}</span>`
        : `<select class="so-duration-select device-duration-select" data-device-id="${deviceId}" title="${t('timedDurationSelect')}">
            <option value="">—</option>
            <option value="1" ${storedDuration === "1" ? "selected" : ""}>${t('timedDuration1h')}</option>
            <option value="4" ${storedDuration === "4" ? "selected" : ""}>${t('timedDuration4h')}</option>
            <option value="12" ${storedDuration === "12" ? "selected" : ""}>${t('timedDuration12h')}</option>
            <option value="24" ${storedDuration === "24" ? "selected" : ""}>${t('timedDuration24h')}</option>
          </select>`;

      // Bouton start/stop manuel
      const startStopHtml = `
        ${durationSelectorHtml}
        <button
          class="so-btn ${isActive ? 'so-btn-stop' : 'so-btn-start'} device-startstop"
          data-entity-id="${switchKey}"
          data-device-id="${deviceId}"
          data-is-active="${isActive}"
          data-is-forced="${isForcedActive ? 'true' : 'false'}"
          title="${isActive ? t('stopManually') : t('startManually')}"
        >${isActive ? t('stop') : t('start')}</button>
      `;

      // Infos disponibilité
      const availHtml = `
        <div class="so-info-grid">
          <div class="so-info-item">
            <span class="so-info-label">${t('nextAvailable')}</span>
            <span class="so-info-value">${formatAvailability(attrs.next_date_available)}</span>
          </div>
          ${attrs.can_change_power ? `
          <div class="so-info-item">
            <span class="so-info-label">${t('powerAvailable')}</span>
            <span class="so-info-value">${formatAvailability(attrs.next_date_available_power)}</span>
          </div>
          ` : ''}
          ${offpeakTime ? `
          <div class="so-info-item">
            <span class="so-info-label">${t('offpeakHours')}</span>
            <span class="so-info-value">${offpeakTime}</span>
          </div>
          ` : ''}
          ${attrs.battery_soc_threshold != null && attrs.battery_soc_threshold > 0 ? `
          <div class="so-info-item">
            <span class="so-info-label">${t('batterySocThreshold')}</span>
            <span class="so-info-value">${attrs.battery_soc_threshold} %</span>
          </div>
          ` : ''}
          <div class="so-info-item">
            <span class="so-info-label">${t('onTime')}</span>
            <span class="so-info-value">${todayOnTimeHms}${maxOnTimeHms ? ' / ' + maxOnTimeHms : ''}</span>
          </div>
        </div>
      `;

      const isCollapsed = this._collapsedDevices[deviceId] !== false;
      const chevronClass = isCollapsed ? 'so-collapse-btn collapsed' : 'so-collapse-btn';
      const physicalClass = isActive ? 'so-device-card-active'
        : isWaiting ? 'so-device-card-waiting'
          : 'so-device-card-inactive';
      const cardStateClass = !isEnabled ? `${physicalClass} so-device-card-disabled` : physicalClass;

      devicesHtml += `
        <div class="so-device-card ${cardStateClass}" data-device-id="${deviceId}">
          <div class="so-device-header">
            <div class="so-device-identity">
              <button class="${chevronClass}" data-collapse-id="${deviceId}" title="${isCollapsed ? t('expand') : t('collapse')}">
                <ha-icon icon="mdi:chevron-down" style="--mdi-icon-size: 20px;"></ha-icon>
              </button>
              <span class="so-device-name">${attrs.device_name || deviceId}</span>
              ${statusBadge}
            </div>
            <div class="so-actions">
              ${startStopHtml}
              ${switchToggleHtml}
            </div>
          </div>
          <div class="so-device-power-row">
            <span><strong style="color:${overBudget ? 'var(--warning-color, #ff9800)' : 'var(--primary-text-color)'};">${currentPower} W</strong> / ${powerMax} W</span>
            ${powerMax > 0 ? `
              <div class="so-power-bar-container">
                ${powerPercent > 0 ? `<div class="so-power-bar${overBudget ? ' so-power-bar-over' : ''}" style="width: ${powerPercent}%"></div>` : ''}
                ${overBudget ? `<div class="so-power-bar-budget" style="left: ${budgetMarkPercent}%"></div>` : ''}
              </div>
            ` : ''}
          </div>
          <div class="so-device-details${isCollapsed ? ' hidden' : ''}">
            ${secondaryInfoHtml}
            ${indicatorsHtml}
            <div class="so-device-meta">
              <div>${t('requiredPower')}: <strong>${requestedPower} W</strong></div>
            </div>
            ${availHtml}
            ${respectHtml}
            <div class="so-device-detail-footer">
              <div class="so-device-detail-history">
                ${this._renderHistoryBar(switchKey, t)}
                ${(attrs.can_change_power || measuredId) ? this._renderPowerHistoryGraph(measuredId || switchKey, powerMax, t, !!measuredId) : ''}
              </div>
              <div class="so-device-detail-controls">
                <button
                  class="so-btn so-btn-reset device-reset-on-time"
                  data-entity-id="sensor.on_time_today_solar_optimizer_${deviceId}"
                  title="${t('resetTitle')}"
                >
                  <ha-icon icon="mdi:timer-refresh-outline" style="--mdi-icon-size: 14px;"></ha-icon>
                  ${t('reset')}
                </button>
                ${prioritySelectHtml}
              </div>
            </div>
          </div>
        </div>
      `;
    });

    const html = `
      <div class="so-grid-stats">
        <div class="so-stat-box">
          <ha-icon icon="mdi:solar-power-variant" style="color:var(--warning-color,#ff9800);margin-bottom:4px;"></ha-icon>
          <span class="so-stat-title">${t('smoothedProduction')}</span>
          <span class="so-stat-value">${powerProduction} W</span>
        </div>
        <div class="so-stat-box">
          <ha-icon icon="mdi:home-lightning-bolt" style="color:var(--primary-color);margin-bottom:4px;"></ha-icon>
          <span class="so-stat-title">${t('netConsumption')}</span>
          <span class="so-stat-value">${powerConsumption} W</span>
        </div>
        <div class="so-stat-box">
          <ha-icon icon="mdi:battery" style="color:var(--success-color,#4caf50);margin-bottom:4px;"></ha-icon>
          <span class="so-stat-title">${t('batterySoc')}</span>
          <span class="so-stat-value">${batterySoc !== "N/A" ? batterySoc + " %" : "N/A"}</span>
        </div>
        <div class="so-stat-box">
          <ha-icon icon="mdi:flash" style="color:var(--primary-color);margin-bottom:4px;"></ha-icon>
          <span class="so-stat-title">${t('totalOptimized')}</span>
          <span class="so-stat-value">${totalPower} W</span>
        </div>
        <div class="so-stat-box">
          <ha-icon icon="mdi:bullseye-arrow" style="color:var(--primary-color);margin-bottom:4px;"></ha-icon>
          <span class="so-stat-title">${t('algoObjective')}</span>
          <span class="so-stat-value">${!isNaN(parseFloat(bestObjective)) ? parseFloat(bestObjective).toFixed(3) : bestObjective}</span>
        </div>
      </div>
      <div style="display:block;">
        <div style="display:flex; justify-content:flex-start; align-items:center; margin-bottom:12px; border-bottom: 1px solid var(--divider-color); padding-bottom: 6px; gap:6px;">
          <button class="so-collapse-btn so-collapse-all" title="${allCollapsed ? t('expandAll') : t('collapseAll')}" style="transform: rotate(${allCollapsed ? '-90deg' : '0deg'});">
            <ha-icon icon="mdi:chevron-down" style="--mdi-icon-size: 20px;"></ha-icon>
          </button>
          <h3 style="margin: 0; font-size: 1.1em;">${t('managedDevices')}</h3>
        </div>
        <div class="so-device-list">
          ${devicesHtml || `<p style="color: var(--secondary-text-color); text-align: center;">${t('noDevices')}</p>`}
        </div>
      </div>
    `;

    // HA appelle set hass() à chaque changement d'état de n'importe quelle entité :
    // ne pas reconstruire le DOM (ni ré-attacher les écouteurs) si rien n'a changé
    const rebuilt = html !== this._lastHtml;
    if (rebuilt) {
      this._lastHtml = html;
      this.content.innerHTML = html;
    }

    // Fixer l'état checked des ha-switch enable (aussi sans rebuild : un toggle local peut diverger de l'état réel)
    this.content.querySelectorAll("ha-switch.device-toggle").forEach(sw => {
      const entityId = sw.getAttribute("data-entity-id");
      const stateObj = this._hass.states[entityId];
      if (stateObj) sw.checked = stateObj.state === "on";
    });

    // Les écouteurs sont déjà attachés aux éléments existants
    if (!rebuilt) return;

    // Attacher les écouteurs pour mémoriser la durée sélectionnée (évite la perte lors des re-renders)
    this.content.querySelectorAll(".device-duration-select").forEach(select => {
      select.addEventListener("change", (e) => {
        const deviceId = e.target.getAttribute("data-device-id");
        if (!this._selectedDurations) this._selectedDurations = {};
        this._selectedDurations[deviceId] = e.target.value;
      });
    });

    // Attacher les écouteurs pour les dropdowns de priorité
    this.content.querySelectorAll(".so-priority-select").forEach(select => {
      select.addEventListener("change", (e) => {
        const entityId = e.target.getAttribute("data-entity-id");
        const value = e.target.value;
        this._hass.callService("select", "select_option", {
          entity_id: entityId,
          option: value
        });
      });
    });

    // Attacher les écouteurs pour les toggles enable
    this.content.querySelectorAll(".device-toggle").forEach(sw => {
      sw.addEventListener("change", (e) => {
        const entityId = sw.getAttribute("data-entity-id");
        const isActive = this._hass.states[entityId].state === "on";
        const service = isActive ? "turn_off" : "turn_on";
        this._hass.callService("switch", service, { entity_id: entityId });
      });
    });

    // Attacher les écouteurs pour les boutons start/stop
    this.content.querySelectorAll(".device-startstop").forEach(btn => {
      btn.addEventListener("click", () => {
        const entityId = btn.getAttribute("data-entity-id");
        const deviceId = btn.getAttribute("data-device-id");
        const isActive = btn.getAttribute("data-is-active") === "true";
        const isForced = btn.getAttribute("data-is-forced") === "true";

        if (isActive) {
          // STOP: si activation forcée active → service stop_device, sinon comportement standard
          if (isForced) {
            this._hass.callService("solar_optimizer", "stop_device", { device_id: deviceId });
          } else {
            this._hass.callService("switch", "turn_off", { entity_id: entityId });
          }
        } else {
          // START: si une durée est sélectionnée → service start_device, sinon comportement standard
          const durationSelect = this.content.querySelector(`.device-duration-select[data-device-id="${deviceId}"]`);
          const duration = durationSelect ? durationSelect.value : "";
          if (duration) {
            this._hass.callService("solar_optimizer", "start_device", { device_id: deviceId, duration: parseInt(duration, 10) });
            if (this._selectedDurations) this._selectedDurations[deviceId] = "";
          } else {
            this._hass.callService("switch", "turn_on", { entity_id: entityId });
          }
        }
      });
    });

    // Attacher les écouteurs pour les boutons reset_on_time
    this.content.querySelectorAll(".device-reset-on-time").forEach(btn => {
      btn.addEventListener("click", () => {
        const entityId = btn.getAttribute("data-entity-id");
        this._hass.callService("solar_optimizer", "reset_on_time", {}, { entity_id: entityId });
      });
    });

    // Attacher les écouteurs pour les boutons plier/déplier individuels
    this.content.querySelectorAll(".so-collapse-btn[data-collapse-id]").forEach(btn => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const deviceId = btn.getAttribute("data-collapse-id");
        // FIX: évaluer l'état courant avant basculement (undefined !== false = true = collapsed)
        const currentlyCollapsed = this._collapsedDevices[deviceId] !== false;
        this._collapsedDevices[deviceId] = !currentlyCollapsed;
        try { localStorage.setItem('solar-optimizer-card-collapsed', JSON.stringify(this._collapsedDevices)); } catch (e) { }
        // Mise à jour en place du DOM pour éviter la race condition avec set hass()
        const card = this.content.querySelector(`.so-device-card[data-device-id="${deviceId}"]`);
        if (card) {
          const details = card.querySelector('.so-device-details');
          const willBeCollapsed = !currentlyCollapsed;
          if (details) details.classList.toggle('hidden', willBeCollapsed);
          btn.classList.toggle('collapsed', willBeCollapsed);
          btn.setAttribute('title', willBeCollapsed ? t('expand') : t('collapse'));
          // Mettre à jour le chevron global
          const stillAllCollapsed = devicesSwitches.length > 0 && devicesSwitches.every(k => {
            const id = k.replace("switch.solar_optimizer_", "");
            return this._collapsedDevices[id] !== false;
          });
          const globalChevron = this.content.querySelector(".so-collapse-all");
          if (globalChevron) globalChevron.style.transform = `rotate(${stillAllCollapsed ? '-90deg' : '0deg'})`;
        }
      });
    });

    // Attacher l'écouteur pour le chevron global
    const globalBtn = this.content.querySelector(".so-collapse-all");
    if (globalBtn) {
      globalBtn.addEventListener("click", (e) => {
        e.stopPropagation();
        const targetCollapsed = !allCollapsed;
        devicesSwitches.forEach(k => {
          const id = k.replace("switch.solar_optimizer_", "");
          this._collapsedDevices[id] = targetCollapsed;
        });
        try { localStorage.setItem('solar-optimizer-card-collapsed', JSON.stringify(this._collapsedDevices)); } catch (e) { }
        // Mise à jour en place du DOM
        this.content.querySelectorAll('.so-device-card[data-device-id]').forEach(card => {
          const deviceId = card.getAttribute('data-device-id');
          const details = card.querySelector('.so-device-details');
          const chevron = card.querySelector('.so-collapse-btn[data-collapse-id]');
          if (details) details.classList.toggle('hidden', targetCollapsed);
          if (chevron) chevron.classList.toggle('collapsed', targetCollapsed);
        });
        globalBtn.style.transform = `rotate(${targetCollapsed ? '-90deg' : '0deg'})`;
      });
    }
  }

  getCardSize() {
    return 3;
  }

  getGridOptions() {
    return {
      columns: 12,
      rows: "auto",
      min_columns: 3,
    };
  }

  static getConfigElement() {
    return document.createElement("solar-optimizer-card-editor");
  }

  static getStubConfig() {
    return {
      type: "custom:solar-optimizer-card"
    };
  }

  setConfig(config) {
    this._config = config;
    if (!this._collapsedDevices) {
      try {
        const saved = localStorage.getItem('solar-optimizer-card-collapsed');
        this._collapsedDevices = saved ? JSON.parse(saved) : {};
      } catch (e) {
        this._collapsedDevices = {};
      }
    }
    if (!this._historyCache) this._historyCache = {};
    if (!this._fetchingHistory) this._fetchingHistory = new Set();
    if (!this._powerHistoryCache) this._powerHistoryCache = {};
    if (!this._fetchingPowerHistory) this._fetchingPowerHistory = new Set();
    if (!this._templateCache) this._templateCache = {};
    if (!this._fetchingTemplates) this._fetchingTemplates = new Set();
    if (!this._selectedDurations) this._selectedDurations = {};

    // Ticker toutes les 30s pour rafraîchir l'affichage du temps restant (timed activation)
    if (!this._timedTicker) {
      this._timedTicker = setInterval(() => {
        if (this._hass) this.updateCard();
      }, 30000);
    }
  }

  disconnectedCallback() {
    if (this._timedTicker) {
      clearInterval(this._timedTicker);
      this._timedTicker = null;
    }
  }

  async _fetchHistory(entityId) {
    const historyHours = (this._config && this._config.history_hours) ? this._config.history_hours : 24;
    const endTime = new Date();
    const startTime = new Date(endTime.getTime() - historyHours * 3600 * 1000);
    try {
      const result = await this._hass.callApi("GET",
        `history/period/${startTime.toISOString()}?filter_entity_id=${encodeURIComponent(entityId)}&end_time=${encodeURIComponent(endTime.toISOString())}&minimal_response&no_attributes`
      );
      this._historyCache[entityId] = {
        data: (result && result[0]) ? result[0] : [],
        startTime,
        endTime,
        fetchedAt: Date.now(),
      };
    } catch (e) {
      console.error("[SolarOptimizerCard] History fetch failed for", entityId, e);
      this._historyCache[entityId] = {
        data: [], startTime, endTime, fetchedAt: Date.now()
      };
    }
    this._fetchingHistory.delete(entityId);
    this.updateCard();
  }

  async _fetchPowerHistory(entityId) {
    const historyHours = (this._config && this._config.history_hours) ? this._config.history_hours : 24;
    const endTime = new Date();
    const startTime = new Date(endTime.getTime() - historyHours * 3600 * 1000);
    try {
      const result = await this._hass.callApi("GET",
        `history/period/${startTime.toISOString()}?filter_entity_id=${encodeURIComponent(entityId)}&end_time=${encodeURIComponent(endTime.toISOString())}`
      );
      this._powerHistoryCache[entityId] = {
        data: (result && result[0]) ? result[0] : [],
        startTime,
        endTime,
        fetchedAt: Date.now(),
      };
    } catch (e) {
      console.error("[SolarOptimizerCard] Power history fetch failed for", entityId, e);
      this._powerHistoryCache[entityId] = {
        data: [], startTime, endTime, fetchedAt: Date.now()
      };
    }
    this._fetchingPowerHistory.delete(entityId);
    this.updateCard();
  }

  // Valeur en W d'un état de capteur (gère kW), null si indisponible
  _powerW(stateObj, attrs) {
    if (!stateObj) return null;
    const v = parseFloat(stateObj.state);
    if (isNaN(v)) return null;
    const unit = (attrs || stateObj.attributes || {}).unit_of_measurement;
    return unit === 'kW' ? v * 1000 : v;
  }

  _renderPowerHistoryGraph(entityId, powerMax, t, measured = false) {
    const CACHE_TTL = 5 * 60 * 1000;
    if (!this._powerHistoryCache) this._powerHistoryCache = {};
    if (!this._fetchingPowerHistory) this._fetchingPowerHistory = new Set();
    const historyHours = (this._config && this._config.history_hours) ? this._config.history_hours : 24;
    const cached = this._powerHistoryCache[entityId];
    const label = `${t('powerHistory')} – ${historyHours}h`;
    let pMax = powerMax > 0 ? powerMax : 1;

    const emptyGraph = `
      <div class="so-history-bar-wrapper" style="margin-top:4px;">
        <svg class="so-power-history-svg" viewBox="0 0 100 30" preserveAspectRatio="none">
          <rect x="0" y="0" width="100" height="30" fill="var(--secondary-background-color, #e0e0e0)" />
        </svg>
        <div class="so-history-bar-label">${label}</div>
      </div>`;

    if (!cached || (Date.now() - cached.fetchedAt > CACHE_TTL)) {
      if (!this._fetchingPowerHistory.has(entityId)) {
        this._fetchingPowerHistory.add(entityId);
        this._fetchPowerHistory(entityId);
      }
      if (!cached) return emptyGraph;
    }

    const { data, startTime, endTime } = cached;
    const totalMs = endTime.getTime() - startTime.getTime();

    // Mesuré : valeur = état du capteur ; sinon attribut current_power du switch
    let lastAttrs = {};
    const points = [...(data || [])]
      .sort((a, b) => new Date(a.last_changed) - new Date(b.last_changed))
      .map(s => {
        if (s.attributes) lastAttrs = s.attributes;
        const p = measured ? this._powerW(s, lastAttrs) : (s.attributes ? parseFloat(s.attributes.current_power) : NaN);
        return { tMs: new Date(s.last_changed).getTime(), p };
      })
      .filter(pt => pt.p != null && !isNaN(pt.p));

    if (points.length === 0) return emptyGraph;
    pMax = Math.max(pMax, ...points.map(pt => pt.p));

    const toPoint = (tMs, power) => {
      const x = ((tMs - startTime.getTime()) / totalMs) * 100;
      const y = 30 - (parseFloat(power) / pMax) * 28;
      return `${x.toFixed(2)},${y.toFixed(2)}`;
    };

    const linePoints = points.map(pt => toPoint(pt.tMs, pt.p));
    linePoints.push(toPoint(endTime.getTime(), points[points.length - 1].p));
    // Ligne pointillée = puissance configurée (budget de l'algorithme), pour comparer au réel
    const budgetY = (30 - (powerMax / pMax) * 28).toFixed(2);
    const budgetLine = (measured && powerMax > 0)
      ? `<line x1="0" y1="${budgetY}" x2="100" y2="${budgetY}" stroke="var(--secondary-text-color)" stroke-width="1" stroke-dasharray="3,3" vector-effect="non-scaling-stroke" />`
      : '';

    const polylinePoints = linePoints.join(' ');
    const polygonPoints = `0,30 ${linePoints.join(' ')} 100,30`;

    return `
      <div class="so-history-bar-wrapper" style="margin-top:4px;">
        <svg class="so-power-history-svg" viewBox="0 0 100 30" preserveAspectRatio="none">
          <polygon points="${polygonPoints}" fill="var(--primary-color)" fill-opacity="0.2" />
          <polyline points="${polylinePoints}" fill="none" stroke="var(--primary-color)" stroke-width="1.5" vector-effect="non-scaling-stroke" />
          ${budgetLine}
        </svg>
        <div class="so-history-bar-label">${label}</div>
      </div>`;
  }

  _evaluateTemplate(template) {
    if (!template || !this._hass) return null;

    if (!this._templateCache) this._templateCache = {};
    if (!this._fetchingTemplates) this._fetchingTemplates = new Set();

    const CACHE_TTL = 5 * 1000; // 5 secondes
    const cached = this._templateCache[template];

    if (!cached || (Date.now() - cached.fetchedAt > CACHE_TTL)) {
      if (!this._fetchingTemplates.has(template)) {
        this._fetchingTemplates.add(template);
        this._hass.callApi('POST', 'template', { template })
          .then(result => {
            this._templateCache[template] = { value: String(result).trim(), fetchedAt: Date.now() };
            this._fetchingTemplates.delete(template);
            if (this._updateTimer) clearTimeout(this._updateTimer);
            this._updateTimer = setTimeout(() => this.updateCard(), 50);
          })
          .catch(() => {
            // Fallback sur l'évaluation regex client-side si l'API échoue
            const fallback = this._evaluateTemplateSimple(template);
            this._templateCache[template] = { value: fallback, fetchedAt: Date.now() };
            this._fetchingTemplates.delete(template);
          });
      }
    }

    return cached ? cached.value : null;
  }

  _evaluateTemplateSimple(template) {
    if (!template || !this._hass) return null;
    return template
      .replace(/\{\{\s*states\(['"]([^'"]+)['"]\)\s*\}\}/g, (_, entityId) => {
        return this._hass.states[entityId]?.state ?? 'unknown';
      })
      .replace(/\{\{\s*state_attr\(['"]([^'"]+)['"]\s*,\s*['"]([^'"]+)['"]\)\s*\}\}/g, (_, entityId, attr) => {
        return this._hass.states[entityId]?.attributes?.[attr] ?? 'unknown';
      });
  }

  _renderHistoryBar(entityId, t) {
    const CACHE_TTL = 5 * 60 * 1000;
    if (!this._historyCache) this._historyCache = {};
    if (!this._fetchingHistory) this._fetchingHistory = new Set();
    const historyHours = (this._config && this._config.history_hours) ? this._config.history_hours : 24;
    const cached = this._historyCache[entityId];
    const label = `${t('historyBar')} – ${historyHours}h`;

    if (!cached || (Date.now() - cached.fetchedAt > CACHE_TTL)) {
      if (!this._fetchingHistory.has(entityId)) {
        this._fetchingHistory.add(entityId);
        this._fetchHistory(entityId);
      }
      if (!cached) {
        return `
          <div class="so-history-bar-wrapper">
            <div class="so-history-bar-container">
              <div class="so-history-segment-off" style="width:100%;"></div>
            </div>
            <div class="so-history-bar-label">${label}</div>
          </div>`;
      }
    }

    const { data, startTime, endTime } = cached;
    const totalMs = endTime.getTime() - startTime.getTime();

    if (!data || data.length === 0) {
      return `
        <div class="so-history-bar-wrapper">
          <div class="so-history-bar-container">
            <div class="so-history-segment-off" style="width:100%;"></div>
          </div>
          <div class="so-history-bar-label">${label}</div>
        </div>`;
    }

    const sorted = [...data].sort((a, b) => new Date(a.last_changed) - new Date(b.last_changed));
    const segments = [];
    for (let i = 0; i < sorted.length; i++) {
      const segStart = Math.max(new Date(sorted[i].last_changed).getTime(), startTime.getTime());
      const segEnd = i < sorted.length - 1
        ? Math.min(new Date(sorted[i + 1].last_changed).getTime(), endTime.getTime())
        : endTime.getTime();
      const widthPct = Math.max(0, ((segEnd - segStart) / totalMs) * 100);
      if (widthPct > 0.01) {
        segments.push({ width: widthPct, isOn: sorted[i].state === "on" });
      }
    }

    if (segments.length === 0) {
      return `
        <div class="so-history-bar-wrapper">
          <div class="so-history-bar-container">
            <div class="so-history-segment-off" style="width:100%;"></div>
          </div>
          <div class="so-history-bar-label">${label}</div>
        </div>`;
    }

    const segmentsHtml = segments.map(seg =>
      `<div class="so-history-segment-${seg.isOn ? 'on' : 'off'}" style="width:${seg.width.toFixed(3)}%;"></div>`
    ).join('');

    return `
      <div class="so-history-bar-wrapper">
        <div class="so-history-bar-container">${segmentsHtml}</div>
        <div class="so-history-bar-label">${label}</div>
      </div>`;
  }
}


class SolarOptimizerCardEditor extends HTMLElement {
  setConfig(config) {
    this._config = config;
    this._render();
  }

  set hass(hass) {
    this._hass = hass;
    this._render();
  }

  connectedCallback() {
    this._render();
  }

  _getDevices() {
    const states = this._hass?.states || {};
    return Object.keys(states)
      .filter(key => key.startsWith("switch.solar_optimizer_") && !key.startsWith("switch.solar_optimizer_enable_"))
      .map(entityId => {
        const deviceId = entityId.replace("switch.solar_optimizer_", "");
        return {
          id: deviceId,
          name: states[entityId].attributes.device_name || deviceId,
        };
      });
  }

  _getOrderedDevices(devices = this._getDevices()) {
    const configuredOrder = Array.isArray(this._config?.device_order) ? this._config.device_order : [];
    const orderIndex = new Map();
    configuredOrder.forEach((deviceId, index) => {
      if (!orderIndex.has(deviceId)) orderIndex.set(deviceId, index);
    });
    return [...devices].sort((a, b) => {
      const aOrder = orderIndex.get(a.id);
      const bOrder = orderIndex.get(b.id);
      if (aOrder === undefined && bOrder === undefined) return 0;
      if (aOrder === undefined) return 1;
      if (bOrder === undefined) return -1;
      return aOrder - bOrder;
    });
  }

  _moveDevice(deviceId, offset) {
    const deviceIds = this._getOrderedDevices().map(device => device.id);
    const currentIndex = deviceIds.indexOf(deviceId);
    const nextIndex = currentIndex + offset;
    if (currentIndex < 0 || nextIndex < 0 || nextIndex >= deviceIds.length) return;
    deviceIds.splice(nextIndex, 0, deviceIds.splice(currentIndex, 1)[0]);
    this._saveDeviceOrder(deviceIds);
  }

  _saveDeviceOrder(deviceIds) {
    const availableIds = new Set(this._getDevices().map(device => device.id));
    const previousOrder = Array.isArray(this._config?.device_order) ? this._config.device_order : [];
    const missingIds = [...new Set(previousOrder.filter(deviceId => !availableIds.has(deviceId)))];
    this._config = { ...this._config, device_order: [...deviceIds, ...missingIds] };
    this._renderedSignature = null;
    this._render();
    this.dispatchEvent(new CustomEvent("config-changed", { detail: { config: this._config }, bubbles: true, composed: true }));
  }

  _render() {
    if (!this._hass) return;
    const lang = this._hass?.locale?.language || navigator.language || 'en';
    const t = translator(lang);
    const historyHours = (this._config && this._config.history_hours) ? this._config.history_hours : 24;
    const showRespectEnabled = this._config?.show_respect_manual_changes;
    const devices = this._getOrderedDevices();
    const signature = JSON.stringify({
      lang,
      historyHours,
      showRespect: showRespectEnabled,
      deviceOrder: this._config?.device_order || [],
      devices: devices.map(device => [device.id, device.name]),
    });
    if (signature === this._renderedSignature) return;
    this._renderedSignature = signature;

    this.innerHTML = `
      <div style="padding: 16px; font-family: var(--paper-font-body1_-_font-family); color: var(--primary-text-color);">
        <h3 style="margin-top: 0; color: var(--primary-color);">Solar Optimizer Card</h3>
        <p style="margin-bottom: 8px;">${t('editorAutoConfig')}</p>
        <p style="margin-top: 0; font-size: 0.9em; color: var(--secondary-text-color);">
          ${t('editorDesc')}
        </p>
        <div style="background-color: var(--secondary-background-color); padding: 12px; border-radius: 6px; font-size: 0.85em; border-left: 4px solid var(--primary-color);">
          ${t('editorNote')}
        </div>
        <div style="margin-top: 16px; display: flex; align-items: center; gap: 12px;">
          <label style="font-size: 0.9em; color: var(--primary-text-color);">${t('editorHistoryHours')}</label>
          <input type="number" id="so-history-hours-input" min="1" max="168" value="${historyHours}"
            style="width: 72px; padding: 4px 8px; border-radius: 4px; border: 1px solid var(--divider-color, #ccc); background: var(--card-background-color, #fff); color: var(--primary-text-color); font-size: 0.9em;">
        </div>
        <div style="margin-top: 12px; display: flex; align-items: center; gap: 8px;">
          <input type="checkbox" id="so-show-respect-input" ${showRespectEnabled ? 'checked' : ''}>
          <label for="so-show-respect-input" style="font-size: 0.9em; color: var(--primary-text-color);">${t('editorShowRespect')}</label>
        </div>
        <div style="margin-top: 16px;">
          <p style="font-size: 0.9em; color: var(--primary-text-color); margin-bottom: 4px;">${t('editorDeviceOrder')}</p>
          <p style="font-size: 0.85em; color: var(--secondary-text-color); margin: 0 0 8px;">${t('editorDeviceOrderDesc')}</p>
          <ol id="so-device-order-list" style="list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 6px;"></ol>
        </div>
        <div style="margin-top: 16px;">
          <p style="font-size: 0.9em; color: var(--primary-text-color); margin-bottom: 4px;">${t('editorSecondaryInfoDesc')}</p>
          <p style="font-size: 0.85em; color: var(--secondary-text-color); margin: 0 0 4px;">${t('editorSecondaryInfoYamlOnly')}</p>
          <pre style="font-size: 0.78em; background: var(--secondary-background-color, #f5f5f5); padding: 8px; border-radius: 4px; overflow-x: auto; color: var(--primary-text-color); margin: 0;">secondary_info:
  device_id: "{{ states('sensor.my_entity') }}"
  device_id2: "{{ state_attr('sensor.my_entity', 'attribute') }}"</pre>
        </div>
      </div>
    `;

    const deviceList = this.querySelector("#so-device-order-list");
    if (devices.length === 0) {
      const empty = document.createElement("li");
      empty.textContent = t('noDevices');
      empty.style.color = "var(--secondary-text-color)";
      deviceList.appendChild(empty);
    }
    devices.forEach((device, index) => {
      const item = document.createElement("li");
      item.draggable = true;
      item.dataset.deviceId = device.id;
      item.style.cssText = "display:flex; align-items:center; gap:8px; padding:8px; border:1px solid var(--divider-color, #ccc); border-radius:6px; background:var(--card-background-color, #fff); cursor:grab;";

      const handle = document.createElement("span");
      handle.textContent = "⠿";
      handle.setAttribute("aria-hidden", "true");
      handle.style.color = "var(--secondary-text-color)";

      const name = document.createElement("span");
      name.textContent = device.name;
      name.style.flex = "1";

      const moveUp = document.createElement("button");
      moveUp.type = "button";
      moveUp.textContent = "↑";
      moveUp.title = t('editorMoveUp');
      moveUp.setAttribute("aria-label", t('editorMoveUp'));
      moveUp.disabled = index === 0;
      moveUp.addEventListener("click", () => this._moveDevice(device.id, -1));

      const moveDown = document.createElement("button");
      moveDown.type = "button";
      moveDown.textContent = "↓";
      moveDown.title = t('editorMoveDown');
      moveDown.setAttribute("aria-label", t('editorMoveDown'));
      moveDown.disabled = index === devices.length - 1;
      moveDown.addEventListener("click", () => this._moveDevice(device.id, 1));

      item.addEventListener("dragstart", event => {
        this._draggedDeviceId = device.id;
        event.dataTransfer?.setData("text/plain", device.id);
        if (event.dataTransfer) event.dataTransfer.effectAllowed = "move";
      });
      item.addEventListener("dragover", event => {
        event.preventDefault();
        if (event.dataTransfer) event.dataTransfer.dropEffect = "move";
      });
      item.addEventListener("drop", event => {
        event.preventDefault();
        const draggedId = this._draggedDeviceId || event.dataTransfer?.getData("text/plain");
        this._draggedDeviceId = null;
        if (!draggedId || draggedId === device.id) return;
        const deviceIds = this._getOrderedDevices().map(current => current.id);
        const draggedIndex = deviceIds.indexOf(draggedId);
        const targetIndex = deviceIds.indexOf(device.id);
        if (draggedIndex < 0 || targetIndex < 0) return;
        const bounds = item.getBoundingClientRect();
        const dropAfter = event.clientY > bounds.top + bounds.height / 2;
        let insertionIndex = targetIndex + (dropAfter ? 1 : 0);
        if (draggedIndex < insertionIndex) insertionIndex--;
        deviceIds.splice(insertionIndex, 0, deviceIds.splice(draggedIndex, 1)[0]);
        this._saveDeviceOrder(deviceIds);
      });
      item.addEventListener("dragend", () => {
        this._draggedDeviceId = null;
      });

      item.append(handle, name, moveUp, moveDown);
      deviceList.appendChild(item);
    });

    const input = this.querySelector("#so-history-hours-input");
    if (input) {
      input.addEventListener("change", (e) => {
        const value = parseInt(e.target.value, 10);
        if (!isNaN(value) && value > 0) {
          this._config = { ...this._config, history_hours: value };
          this.dispatchEvent(new CustomEvent("config-changed", { detail: { config: this._config }, bubbles: true, composed: true }));
        }
      });
    }

    const showRespect = this.querySelector("#so-show-respect-input");
    if (showRespect) {
      showRespect.addEventListener("change", (e) => {
        this._config = { ...this._config, show_respect_manual_changes: e.target.checked };
        this.dispatchEvent(new CustomEvent("config-changed", { detail: { config: this._config }, bubbles: true, composed: true }));
      });
    }
  }
}

// Enregistrer l'éditeur personnalisé
customElements.define("solar-optimizer-card-editor", SolarOptimizerCardEditor);

// Afficher un log au démarrage dans la console du navigateur avec la version de la carte
console.info(
  `%c  SOLAR-OPTIMIZER-CARD  %c Version 1.5.0 `,
  "color: white; background: #4caf50; font-weight: bold;",
  "color: #4caf50; background: white; font-weight: bold; border: 1px solid #4caf50;"
);

// Enregistrer l'élément personnalisé avec la clé custom de la carte
customElements.define("solar-optimizer-card", SolarOptimizerCard);

// Ajout de la carte au configurateur de cartes de Home Assistant (Lovelace)
window.customCards = window.customCards || [];
window.customCards.push({
  type: "solar-optimizer-card",
  name: "Solar Optimizer Card",
  preview: true,
  description: "Interactive card to control and monitor devices managed by the Solar Optimizer load scheduler."
});
