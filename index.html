<!DOCTYPE html>
<html lang="it" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>StatsCalcio Pro - Analisi Tiri e Corner</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Chart.js per grafici interattivi -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <!-- Google Fonts: Inter -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['Inter', 'sans-serif'],
                    },
                    colors: {
                        slate: {
                            850: '#152033',
                            900: '#0f172a',
                            950: '#020617',
                        },
                        emerald: {
                            450: '#10b981',
                        },
                        electric: {
                            500: '#3b82f6',
                        }
                    }
                }
            }
        }
    </script>
    <style>
        body {
            background-color: #0f172a;
            color: #f8fafc;
            font-family: 'Inter', sans-serif;
            overflow-x: hidden;
        }
        /* Scrollbar personalizzata per tema scuro */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #0f172a; 
        }
        ::-webkit-scrollbar-thumb {
            background: #334155; 
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #475569; 
        }
        .glass-card {
            background-color: #1e293b;
            border: 1px solid rgba(255, 255, 255, 0.06);
            box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.3);
        }
        .sort-icon {
            display: inline-flex;
            vertical-align: middle;
            margin-left: 4px;
            opacity: 0.4;
            transition: opacity 0.2s;
        }
        th:hover .sort-icon, th.active-sort .sort-icon {
            opacity: 1;
            color: #10b981;
        }
        /* Animazione fluida per il modale */
        .modal-enter {
            animation: fadeIn 0.2s ease-out forwards;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: scale(0.96); }
            to { opacity: 1; transform: scale(1); }
        }
    </style>
</head>
<body class="min-h-screen flex flex-col antialiased selection:bg-emerald-500/30 selection:text-emerald-200">

    <!-- HEADER / NAVBAR -->
    <header class="sticky top-0 z-30 bg-slate-900/90 backdrop-blur-md border-b border-slate-800">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
            <div class="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
                
                <!-- Brand & Title -->
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-500 to-blue-600 flex items-center justify-center shadow-lg shadow-emerald-500/20">
                        <i data-lucide="activity" class="w-6 h-6 text-white"></i>
                    </div>
                    <div>
                        <h1 class="text-xl sm:text-2xl font-bold tracking-tight text-white flex items-center gap-2">
                            StatsCalcio <span class="text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 to-blue-500">Pro</span>
                        </h1>
                        <p class="text-xs sm:text-sm text-slate-400 font-medium">Top 5 Europa • Modello Poisson Tiri in Porta &amp; Corner</p>
                    </div>
                </div>

                <!-- Controls: League, Timeframe, Threshold, Import & Custom Data Button -->
                <div class="flex flex-wrap items-center gap-2 sm:gap-2.5">
                    <!-- Selettore Campionato -->
                    <div class="relative flex-1 sm:flex-none min-w-[140px]">
                        <i data-lucide="trophy" class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none"></i>
                        <select id="leagueFilter" class="w-full bg-slate-800 hover:bg-slate-750 text-slate-200 text-xs sm:text-sm font-medium rounded-xl border border-slate-700 pl-9 pr-7 py-2.5 focus:outline-none focus:ring-2 focus:ring-emerald-500/50 transition cursor-pointer appearance-none">
                            <option value="ALL">Tutti i Top 5</option>
                            <option value="Serie A">Serie A</option>
                            <option value="Premier League">Premier League</option>
                            <option value="La Liga">La Liga</option>
                            <option value="Bundesliga">Bundesliga</option>
                            <option value="Ligue 1">Ligue 1</option>
                        </select>
                        <i data-lucide="chevron-down" class="w-3.5 h-3.5 text-slate-400 absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none"></i>
                    </div>

                    <!-- Selettore Periodo -->
                    <div class="relative flex-1 sm:flex-none min-w-[135px]">
                        <i data-lucide="calendar" class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none"></i>
                        <select id="periodFilter" class="w-full bg-slate-800 hover:bg-slate-750 text-slate-200 text-xs sm:text-sm font-medium rounded-xl border border-slate-700 pl-9 pr-7 py-2.5 focus:outline-none focus:ring-2 focus:ring-blue-500/50 transition cursor-pointer appearance-none">
                            <option value="season">Stagione Intera</option>
                            <option value="last5">Ultime 5 Partite</option>
                        </select>
                        <i data-lucide="chevron-down" class="w-3.5 h-3.5 text-slate-400 absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none"></i>
                    </div>

                    <!-- Toggle Soglia Rapida -->
                    <div class="flex items-center bg-slate-800 border border-slate-700 rounded-xl p-1" role="group" aria-label="Soglia Over">
                        <button type="button" data-threshold="8.5" class="threshold-btn px-2.5 py-1.5 text-xs font-semibold rounded-lg text-slate-400 hover:text-white transition">O 8.5</button>
                        <button type="button" data-threshold="9.5" class="threshold-btn px-2.5 py-1.5 text-xs font-semibold rounded-lg text-slate-400 hover:text-white transition">O 9.5</button>
                        <button type="button" data-threshold="10.5" class="threshold-btn px-2.5 py-1.5 text-xs font-semibold rounded-lg bg-emerald-600 text-white shadow transition">O 10.5</button>
                    </div>

                    <!-- Pulsante Importa JSON -->
                    <label for="importJsonInput" title="Importa file data.json" class="flex items-center justify-center gap-1.5 bg-slate-800 hover:bg-slate-700 border border-slate-700 text-slate-200 text-xs sm:text-sm font-semibold px-3 py-2.5 rounded-xl cursor-pointer transition">
                        <i data-lucide="upload" class="w-4 h-4 text-blue-400"></i>
                        <span class="hidden sm:inline">Importa</span>
                        <input type="file" id="importJsonInput" accept=".json,application/json" class="hidden">
                    </label>

                    <!-- Pulsante Dati Custom -->
                    <button id="openModalBtn" class="flex items-center justify-center gap-2 bg-gradient-to-r from-emerald-600 to-emerald-500 hover:from-emerald-500 hover:to-emerald-400 text-white text-xs sm:text-sm font-semibold px-3.5 py-2.5 rounded-xl shadow-lg shadow-emerald-900/40 transition transform active:scale-95">
                        <i data-lucide="plus-circle" class="w-4 h-4"></i>
                        <span class="hidden sm:inline">Dati Custom</span>
                        <span class="sm:hidden">Custom</span>
                    </button>
                </div>
            </div>
        </div>
    </header>

    <!-- MAIN CONTENT -->
    <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-8 space-y-6">

        <!-- Avviso Dati Dimostrativi e Modello Poisson -->
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 bg-slate-800/60 border border-slate-700/60 rounded-xl px-4 py-2.5 text-xs text-slate-400">
            <div class="flex items-center gap-2">
                <i data-lucide="info" class="w-4 h-4 text-blue-400 shrink-0"></i>
                <span><strong class="text-slate-300">Nota:</strong> I dati di base dei Top 5 campionati sono esempi statistici realistici modificabili tramite <em>"Dati Custom"</em>, <em>"Importa"</em> o un file automatico <code>data.json</code>. Le probabilità <span class="text-emerald-400 font-semibold threshold-label">Over 10.5</span> e la Quota Equa sono stimate tramite <strong>modello di Poisson</strong> (media partita = squadra × 2 per la classifica singola, e somma reale nel Simulatore).</span>
            </div>
            <button id="resetDataBtn" class="text-emerald-400 hover:text-emerald-300 font-medium underline underline-offset-2 self-start sm:self-auto shrink-0 transition">
                Ripristina demo
            </button>
        </div>

        <!-- 1. KPI CARDS -->
        <section class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5">
            <!-- KPI 1: Top Tiri in Porta -->
            <div class="glass-card rounded-2xl p-5 relative overflow-hidden group hover:border-emerald-500/40 transition duration-300">
                <div class="absolute -right-4 -top-4 w-24 h-24 bg-emerald-500/10 rounded-full blur-xl group-hover:bg-emerald-500/20 transition"></div>
                <div class="flex items-start justify-between mb-3">
                    <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Top Tiri in Porta</span>
                    <div class="p-2 rounded-lg bg-emerald-500/10 text-emerald-400">
                        <i data-lucide="target" class="w-4 h-4"></i>
                    </div>
                </div>
                <div id="kpiTopShotsTeam" class="text-lg font-bold text-white truncate">--</div>
                <div class="mt-2 flex items-baseline justify-between gap-2">
                    <div>
                        <span id="kpiTopShotsVal" class="text-2xl font-extrabold text-emerald-400">--</span>
                        <span class="text-xs text-slate-400">/pg</span>
                    </div>
                    <span id="kpiTopShotsProb" class="text-xs font-bold px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">--% O10.5</span>
                </div>
            </div>

            <!-- KPI 2: Top Corner -->
            <div class="glass-card rounded-2xl p-5 relative overflow-hidden group hover:border-blue-500/40 transition duration-300">
                <div class="absolute -right-4 -top-4 w-24 h-24 bg-blue-500/10 rounded-full blur-xl group-hover:bg-blue-500/20 transition"></div>
                <div class="flex items-start justify-between mb-3">
                    <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Top Corner</span>
                    <div class="p-2 rounded-lg bg-blue-500/10 text-blue-400">
                        <i data-lucide="flag" class="w-4 h-4"></i>
                    </div>
                </div>
                <div id="kpiTopCornersTeam" class="text-lg font-bold text-white truncate">--</div>
                <div class="mt-2 flex items-baseline justify-between gap-2">
                    <div>
                        <span id="kpiTopCornersVal" class="text-2xl font-extrabold text-blue-400">--</span>
                        <span class="text-xs text-slate-400">/pg</span>
                    </div>
                    <span id="kpiTopCornersProb" class="text-xs font-bold px-2 py-0.5 rounded-full bg-blue-500/15 text-blue-300 border border-blue-500/30">--% O10.5</span>
                </div>
            </div>

            <!-- KPI 3: Top Probabilità Combinata -->
            <div class="glass-card rounded-2xl p-5 relative overflow-hidden group hover:border-purple-500/40 transition duration-300">
                <div class="absolute -right-4 -top-4 w-24 h-24 bg-purple-500/10 rounded-full blur-xl group-hover:bg-purple-500/20 transition"></div>
                <div class="flex items-start justify-between mb-3">
                    <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Top Combo <span class="threshold-short">O10.5</span></span>
                    <div class="p-2 rounded-lg bg-purple-500/10 text-purple-400">
                        <i data-lucide="zap" class="w-4 h-4"></i>
                    </div>
                </div>
                <div id="kpiTopComboTeam" class="text-lg font-bold text-white truncate">--</div>
                <div class="mt-2 flex items-baseline justify-between gap-2">
                    <span id="kpiTopComboVal" class="text-2xl font-extrabold text-purple-400">--%</span>
                    <span id="kpiTopComboOdds" class="text-xs font-semibold text-amber-300 bg-amber-500/15 border border-amber-500/30 px-2 py-0.5 rounded-full">Quota --</span>
                </div>
            </div>

            <!-- KPI 4: Media Europa Top 5 (% Combo) -->
            <div class="glass-card rounded-2xl p-5 relative overflow-hidden group hover:border-amber-500/30 transition duration-300">
                <div class="flex items-start justify-between mb-3">
                    <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Media Europa (% Combo)</span>
                    <div class="p-2 rounded-lg bg-slate-800 text-amber-400">
                        <i data-lucide="globe" class="w-4 h-4"></i>
                    </div>
                </div>
                <div class="flex items-baseline gap-2 mt-1">
                    <span id="kpiAvgCombo" class="text-3xl font-extrabold text-white">--%</span>
                    <span id="kpiAvgComboOdds" class="text-xs font-medium text-slate-300 bg-slate-800 border border-slate-700 px-2 py-0.5 rounded-full">Q. --</span>
                </div>
                <p id="kpiAvgComboSub" class="text-xs text-slate-400 mt-3">Media calcolata sulle squadre filtrate</p>
            </div>
        </section>

        <!-- 2. CHARTS SECTION -->
        <section class="grid grid-cols-1 lg:grid-cols-2 gap-5">
            <!-- Grafico 1: Top 10 % Over Tiri vs % Over Corner -->
            <div class="glass-card rounded-2xl p-5 flex flex-col">
                <div class="flex items-center justify-between mb-4">
                    <div>
                        <h2 class="text-base font-bold text-white flex items-center gap-2">
                            <span class="w-2.5 h-2.5 rounded-full bg-gradient-to-r from-emerald-500 to-blue-500"></span>
                            Top 10: % <span class="threshold-label">Over 10.5</span> Tiri vs Corner
                        </h2>
                        <p class="text-xs text-slate-400 mt-0.5">Confronto probabilità Poisson ordinate per indice combinato</p>
                    </div>
                </div>
                <div class="relative w-full h-72 sm:h-80">
                    <canvas id="comparisonChart"></canvas>
                </div>
            </div>

            <!-- Grafico 2: Scatter Plot Correlazione -->
            <div class="glass-card rounded-2xl p-5 flex flex-col">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-4">
                    <div>
                        <h2 class="text-base font-bold text-white flex items-center gap-2">
                            <i data-lucide="scatter-chart" class="w-4 h-4 text-purple-400"></i>
                            Mappa di Pressione Offensiva (Tiri vs Corner)
                        </h2>
                        <p class="text-xs text-slate-400 mt-0.5">Dimensione punto = Probabilità Combinata <span class="threshold-label">Over 10.5</span></p>
                    </div>
                    <div class="flex flex-wrap items-center gap-2 text-[11px] text-slate-300 bg-slate-800/80 px-2.5 py-1 rounded-lg border border-slate-700/60">
                        <span class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-emerald-400"></span>Serie A</span>
                        <span class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-blue-400"></span>Premier</span>
                        <span class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-amber-400"></span>La Liga</span>
                        <span class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-rose-400"></span>Bundes</span>
                        <span class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-purple-400"></span>Ligue 1</span>
                    </div>
                </div>
                <div class="relative w-full h-72 sm:h-80">
                    <canvas id="scatterChart"></canvas>
                </div>
            </div>
        </section>

        <!-- 3. SIMULATORE PARTITA / CALCOLATORE COMBO -->
        <section class="glass-card rounded-2xl p-5 sm:p-6 border border-purple-500/20 relative overflow-hidden">
            <div class="absolute -right-10 -top-10 w-40 h-40 bg-purple-600/10 rounded-full blur-3xl pointer-events-none"></div>
            <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-5">
                <div>
                    <h2 class="text-lg font-bold text-white flex items-center gap-2">
                        <i data-lucide="cpu" class="w-5 h-5 text-purple-400"></i>
                        Simulatore Partita &amp; Calcolatore Combo (Poisson)
                    </h2>
                    <p class="text-xs text-slate-400 mt-0.5">Seleziona due squadre dai Top 5 campionati per stimare la probabilità combinata reale del match</p>
                </div>
                <div class="flex items-center gap-2 text-xs text-purple-300 bg-purple-500/10 border border-purple-500/25 px-3 py-1.5 rounded-xl">
                    <i data-lucide="sliders" class="w-3.5 h-3.5"></i>
                    <span>Soglia attiva: <strong class="threshold-label">Over 10.5</strong></span>
                </div>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 items-center">
                <!-- Selezione Squadre -->
                <div class="lg:col-span-5 grid grid-cols-1 sm:grid-cols-11 gap-3 items-center">
                    <div class="sm:col-span-5">
                        <label class="block text-[11px] font-semibold uppercase tracking-wider text-slate-400 mb-1.5">Squadra Casa</label>
                        <select id="simHomeTeam" class="w-full bg-slate-900 text-sm font-semibold text-white border border-slate-700 rounded-xl px-3 py-2.5 focus:outline-none focus:ring-2 focus:ring-emerald-500/50 cursor-pointer"></select>
                    </div>
                    <div class="sm:col-span-1 text-center font-extrabold text-slate-500 text-xs pt-4 sm:pt-5">VS</div>
                    <div class="sm:col-span-5">
                        <label class="block text-[11px] font-semibold uppercase tracking-wider text-slate-400 mb-1.5">Squadra Trasferta</label>
                        <select id="simAwayTeam" class="w-full bg-slate-900 text-sm font-semibold text-white border border-slate-700 rounded-xl px-3 py-2.5 focus:outline-none focus:ring-2 focus:ring-blue-500/50 cursor-pointer"></select>
                    </div>
                </div>

                <!-- Risultati Simulazione -->
                <div class="lg:col-span-7 grid grid-cols-1 sm:grid-cols-3 gap-3">
                    <!-- Tiri Attesi -->
                    <div class="bg-slate-900/75 border border-slate-700/70 rounded-xl p-3.5 text-center">
                        <span class="text-[11px] font-semibold uppercase text-slate-400 block mb-1">Tiri in Porta Attesi</span>
                        <div id="simExpShots" class="text-xl font-extrabold text-emerald-400">--</div>
                        <div class="mt-1.5 text-xs text-slate-300">
                            <span class="threshold-label">Over 10.5</span>: <strong id="simProbShots" class="text-emerald-300">--%</strong>
                        </div>
                    </div>

                    <!-- Corner Attesi -->
                    <div class="bg-slate-900/75 border border-slate-700/70 rounded-xl p-3.5 text-center">
                        <span class="text-[11px] font-semibold uppercase text-slate-400 block mb-1">Corner Totali Attesi</span>
                        <div id="simExpCorners" class="text-xl font-extrabold text-blue-400">--</div>
                        <div class="mt-1.5 text-xs text-slate-300">
                            <span class="threshold-label">Over 10.5</span>: <strong id="simProbCorners" class="text-blue-300">--%</strong>
                        </div>
                    </div>

                    <!-- Combo & Quota Equa -->
                    <div class="bg-gradient-to-br from-purple-900/40 to-slate-900/90 border border-purple-500/40 rounded-xl p-3.5 text-center">
                        <span class="text-[11px] font-semibold uppercase text-purple-300 block mb-1">Combo <span class="threshold-short">O10.5</span></span>
                        <div id="simProbCombo" class="text-xl font-extrabold text-white">--%</div>
                        <div class="mt-1.5 inline-flex items-center gap-1 text-xs font-bold text-amber-300 bg-amber-500/15 border border-amber-500/30 px-2 py-0.5 rounded-full">
                            Quota equa: <span id="simFairOdds">--</span>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- 4. DATA TABLE SECTION -->
        <section class="glass-card rounded-2xl overflow-hidden">
            <div class="p-5 border-b border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                <div>
                    <h2 class="text-lg font-bold text-white">Classifica Probabilità Top 5 Europa</h2>
                    <p class="text-xs text-slate-400 mt-0.5">Clicca sulle intestazioni per ordinare • Badge verde = alta probabilità, ambra = media, blu/grigio = bassa</p>
                </div>
                <!-- Barra di ricerca -->
                <div class="relative w-full sm:w-72">
                    <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none"></i>
                    <input type="text" id="searchInput" placeholder="Cerca squadra..." class="w-full bg-slate-900/90 text-sm text-white placeholder-slate-500 border border-slate-700 rounded-xl pl-9 pr-4 py-2 focus:outline-none focus:ring-2 focus:ring-emerald-500/50 transition">
                </div>
            </div>

            <div class="overflow-x-auto">
                <table class="w-full text-left border-collapse">
                    <thead>
                        <tr class="bg-slate-800/60 text-xs uppercase tracking-wider text-slate-400 font-semibold border-b border-slate-700/80">
                            <th class="px-4 py-3.5 text-center w-12">#</th>
                            <th class="px-4 py-3.5 cursor-pointer select-none" data-sort="name">
                                Squadra <span class="sort-icon"><i data-lucide="chevrons-up-down" class="w-3.5 h-3.5"></i></span>
                            </th>
                            <th class="px-4 py-3.5 cursor-pointer select-none hidden md:table-cell" data-sort="league">
                                Campionato <span class="sort-icon"><i data-lucide="chevrons-up-down" class="w-3.5 h-3.5"></i></span>
                            </th>
                            <th class="px-4 py-3.5 text-right cursor-pointer select-none" data-sort="shotsAvg">
                                Tiri (Media) <span class="sort-icon"><i data-lucide="chevrons-up-down" class="w-3.5 h-3.5"></i></span>
                            </th>
                            <th class="px-4 py-3.5 text-center cursor-pointer select-none text-emerald-400" data-sort="probShots">
                                % <span class="threshold-short">O10.5</span> Tiri <span class="sort-icon"><i data-lucide="chevrons-up-down" class="w-3.5 h-3.5"></i></span>
                            </th>
                            <th class="px-4 py-3.5 text-right cursor-pointer select-none" data-sort="cornersAvg">
                                Corner (Media) <span class="sort-icon"><i data-lucide="chevrons-up-down" class="w-3.5 h-3.5"></i></span>
                            </th>
                            <th class="px-4 py-3.5 text-center cursor-pointer select-none text-blue-400" data-sort="probCorners">
                                % <span class="threshold-short">O10.5</span> Corner <span class="sort-icon"><i data-lucide="chevrons-up-down" class="w-3.5 h-3.5"></i></span>
                            </th>
                            <th class="px-4 py-3.5 text-center cursor-pointer select-none text-purple-400" data-sort="probCombo">
                                % Combo <span class="sort-icon"><i data-lucide="chevrons-up-down" class="w-3.5 h-3.5"></i></span>
                            </th>
                            <th class="px-4 py-3.5 text-center cursor-pointer select-none text-amber-400" data-sort="fairOdds">
                                Quota Equa <span class="sort-icon"><i data-lucide="chevrons-up-down" class="w-3.5 h-3.5"></i></span>
                            </th>
                            <th class="px-4 py-3.5 text-center w-16">Mod.</th>
                        </tr>
                    </thead>
                    <tbody id="tableBody" class="divide-y divide-slate-800/80 text-sm">
                        <!-- Righe generate dinamicamente -->
                    </tbody>
                </table>
            </div>
            <div id="emptyState" class="hidden py-12 text-center text-slate-400">
                <i data-lucide="search-x" class="w-10 h-10 mx-auto mb-2 opacity-50"></i>
                <p>Nessuna squadra trovata con i filtri attuali.</p>
            </div>
        </section>
    </main>

    <!-- FOOTER -->
    <footer class="border-t border-slate-800/80 bg-slate-900/50 py-5 mt-8">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-slate-500">
            <p>© 2026 StatsCalcio Pro — Analisi Top 5 Europa con Distribuzione di Poisson</p>
            <p>Quota Equa Implicita = 100 / Probabilità Combo (%)</p>
        </div>
    </footer>

    <!-- MODALE DATI CUSTOM -->
    <div id="customDataModal" class="fixed inset-0 z-50 hidden items-center justify-center bg-slate-950/75 backdrop-blur-sm p-4">
        <div class="glass-card w-full max-w-lg rounded-2xl overflow-hidden modal-enter border border-slate-700">
            <div class="flex items-center justify-between px-6 py-4 border-b border-slate-800 bg-slate-800/40">
                <h3 id="modalTitle" class="text-lg font-bold text-white flex items-center gap-2">
                    <i data-lucide="database" class="w-5 h-5 text-emerald-400"></i>
                    Aggiungi / Modifica Squadra
                </h3>
                <button id="closeModalBtn" class="text-slate-400 hover:text-white p-1 rounded-lg hover:bg-slate-800 transition">
                    <i data-lucide="x" class="w-5 h-5"></i>
                </button>
            </div>
            <form id="customDataForm" class="p-6 space-y-4">
                <input type="hidden" id="editTeamId">
                
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                        <label class="block text-xs font-semibold text-slate-300 uppercase mb-1.5">Nome Squadra *</label>
                        <input type="text" id="inputName" required placeholder="es. Bologna" class="w-full bg-slate-900 border border-slate-700 rounded-xl px-3.5 py-2.5 text-sm text-white focus:outline-none focus:ring-2 focus:ring-emerald-500/50">
                    </div>
                    <div>
                        <label class="block text-xs font-semibold text-slate-300 uppercase mb-1.5">Campionato *</label>
                        <select id="inputLeague" class="w-full bg-slate-900 border border-slate-700 rounded-xl px-3.5 py-2.5 text-sm text-white focus:outline-none focus:ring-2 focus:ring-emerald-500/50">
                            <option value="Serie A">Serie A</option>
                            <option value="Premier League">Premier League</option>
                            <option value="La Liga">La Liga</option>
                            <option value="Bundesliga">Bundesliga</option>
                            <option value="Ligue 1">Ligue 1</option>
                        </select>
                    </div>
                </div>

                <div class="p-3.5 bg-slate-900/60 rounded-xl border border-slate-800 space-y-3">
                    <p class="text-xs font-semibold text-emerald-400 uppercase tracking-wider">Dati Stagione Intera</p>
                    <div class="grid grid-cols-3 gap-3">
                        <div>
                            <label class="block text-xs text-slate-400 mb-1">Partite</label>
                            <input type="number" id="inputSeasonMatches" min="1" required value="16" class="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:ring-2 focus:ring-emerald-500/50">
                        </div>
                        <div>
                            <label class="block text-xs text-slate-400 mb-1">Tiri in Porta</label>
                            <input type="number" id="inputSeasonShots" min="0" required value="80" class="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:ring-2 focus:ring-emerald-500/50">
                        </div>
                        <div>
                            <label class="block text-xs text-slate-400 mb-1">Corner Tot.</label>
                            <input type="number" id="inputSeasonCorners" min="0" required value="85" class="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:ring-2 focus:ring-blue-500/50">
                        </div>
                    </div>
                </div>

                <div class="p-3.5 bg-slate-900/60 rounded-xl border border-slate-800 space-y-3">
                    <p class="text-xs font-semibold text-blue-400 uppercase tracking-wider">Ultime 5 Partite</p>
                    <div class="grid grid-cols-2 gap-3">
                        <div>
                            <label class="block text-xs text-slate-400 mb-1">Tiri in Porta (5 PG)</label>
                            <input type="number" id="inputLast5Shots" min="0" required value="26" class="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:ring-2 focus:ring-emerald-500/50">
                        </div>
                        <div>
                            <label class="block text-xs text-slate-400 mb-1">Corner Tot. (5 PG)</label>
                            <input type="number" id="inputLast5Corners" min="0" required value="28" class="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:ring-2 focus:ring-blue-500/50">
                        </div>
                    </div>
                </div>

                <div class="flex items-center justify-end gap-3 pt-2">
                    <button type="button" id="cancelModalBtn" class="px-4 py-2 rounded-xl text-sm font-medium text-slate-300 hover:bg-slate-800 transition">
                        Annulla
                    </button>
                    <button type="submit" class="px-5 py-2 rounded-xl text-sm font-semibold bg-emerald-600 hover:bg-emerald-500 text-white shadow-lg shadow-emerald-900/40 transition">
                        Salva Dati
                    </button>
                </div>
            </form>
        </div>
    </div>

    <!-- TOAST NOTIFICATION -->
    <div id="toast" class="fixed bottom-5 right-5 z-50 hidden items-center gap-2 bg-slate-800 border border-emerald-500/40 text-white text-sm px-4 py-3 rounded-xl shadow-2xl">
        <i data-lucide="check-circle" class="w-4 h-4 text-emerald-400"></i>
        <span id="toastMessage">Operazione completata</span>
    </div>

    <!-- JAVASCRIPT LOGIC -->
    <script>
        // Dati dimostrativi realistici per i Top 5 Campionati Europei
        const DEFAULT_TEAMS = [
            // Serie A
            { id: 'sa1', name: 'Inter', league: 'Serie A', season: { matches: 16, shots: 98, corners: 108 }, last5: { matches: 5, shots: 32, corners: 35 } },
            { id: 'sa2', name: 'Atalanta', league: 'Serie A', season: { matches: 16, shots: 94, corners: 96 }, last5: { matches: 5, shots: 31, corners: 32 } },
            { id: 'sa3', name: 'Napoli', league: 'Serie A', season: { matches: 16, shots: 86, corners: 99 }, last5: { matches: 5, shots: 27, corners: 31 } },
            { id: 'sa4', name: 'Milan', league: 'Serie A', season: { matches: 16, shots: 84, corners: 91 }, last5: { matches: 5, shots: 25, corners: 28 } },
            { id: 'sa5', name: 'Juventus', league: 'Serie A', season: { matches: 16, shots: 78, corners: 88 }, last5: { matches: 5, shots: 23, corners: 26 } },
            { id: 'sa6', name: 'Lazio', league: 'Serie A', season: { matches: 16, shots: 82, corners: 85 }, last5: { matches: 5, shots: 26, corners: 29 } },
            { id: 'sa7', name: 'Roma', league: 'Serie A', season: { matches: 16, shots: 76, corners: 82 }, last5: { matches: 5, shots: 24, corners: 27 } },

            // Premier League
            { id: 'pl1', name: 'Manchester City', league: 'Premier League', season: { matches: 16, shots: 112, corners: 132 }, last5: { matches: 5, shots: 36, corners: 43 } },
            { id: 'pl2', name: 'Liverpool', league: 'Premier League', season: { matches: 16, shots: 108, corners: 116 }, last5: { matches: 5, shots: 35, corners: 37 } },
            { id: 'pl3', name: 'Arsenal', league: 'Premier League', season: { matches: 16, shots: 99, corners: 124 }, last5: { matches: 5, shots: 30, corners: 41 } },
            { id: 'pl4', name: 'Chelsea', league: 'Premier League', season: { matches: 16, shots: 96, corners: 102 }, last5: { matches: 5, shots: 32, corners: 33 } },
            { id: 'pl5', name: 'Tottenham', league: 'Premier League', season: { matches: 16, shots: 92, corners: 114 }, last5: { matches: 5, shots: 29, corners: 36 } },
            { id: 'pl6', name: 'Newcastle', league: 'Premier League', season: { matches: 16, shots: 81, corners: 98 }, last5: { matches: 5, shots: 24, corners: 30 } },

            // La Liga
            { id: 'll1', name: 'Real Madrid', league: 'La Liga', season: { matches: 16, shots: 106, corners: 105 }, last5: { matches: 5, shots: 34, corners: 34 } },
            { id: 'll2', name: 'Barcellona', league: 'La Liga', season: { matches: 16, shots: 110, corners: 112 }, last5: { matches: 5, shots: 37, corners: 36 } },
            { id: 'll3', name: 'Atletico Madrid', league: 'La Liga', season: { matches: 16, shots: 85, corners: 92 }, last5: { matches: 5, shots: 27, corners: 29 } },
            { id: 'll4', name: 'Athletic Bilbao', league: 'La Liga', season: { matches: 16, shots: 79, corners: 95 }, last5: { matches: 5, shots: 25, corners: 31 } },

            // Bundesliga
            { id: 'bl1', name: 'Bayern Monaco', league: 'Bundesliga', season: { matches: 16, shots: 116, corners: 120 }, last5: { matches: 5, shots: 38, corners: 39 } },
            { id: 'bl2', name: 'Bayer Leverkusen', league: 'Bundesliga', season: { matches: 16, shots: 104, corners: 108 }, last5: { matches: 5, shots: 33, corners: 35 } },
            { id: 'bl3', name: 'Borussia Dortmund', league: 'Bundesliga', season: { matches: 16, shots: 95, corners: 102 }, last5: { matches: 5, shots: 30, corners: 33 } },
            { id: 'bl4', name: 'Lipsia', league: 'Bundesliga', season: { matches: 16, shots: 89, corners: 94 }, last5: { matches: 5, shots: 28, corners: 30 } },

            // Ligue 1
            { id: 'l1_1', name: 'PSG', league: 'Ligue 1', season: { matches: 16, shots: 114, corners: 118 }, last5: { matches: 5, shots: 37, corners: 38 } },
            { id: 'l1_2', name: 'Monaco', league: 'Ligue 1', season: { matches: 16, shots: 91, corners: 97 }, last5: { matches: 5, shots: 29, corners: 31 } },
            { id: 'l1_3', name: 'Lilla', league: 'Ligue 1', season: { matches: 16, shots: 82, corners: 89 }, last5: { matches: 5, shots: 26, corners: 28 } },
            { id: 'l1_4', name: 'Marsiglia', league: 'Ligue 1', season: { matches: 16, shots: 88, corners: 93 }, last5: { matches: 5, shots: 28, corners: 30 } }
        ];

        // Stato applicazione
        let teamsData = loadTeamsFromStorage();
        let currentSort = { key: 'probCombo', dir: 'desc' };
        let currentThreshold = 10.5;
        let charts = { comparison: null, scatter: null };

        // --- FUNZIONI MATEMATICHE POISSON ---
        function poissonCDF(lambda, k) {
            if (lambda <= 0) return 1;
            let sum = 0;
            let term = Math.exp(-lambda);
            sum += term;
            for (let i = 1; i <= k; i++) {
                term = term * (lambda / i);
                sum += term;
            }
            return sum;
        }

        function probOver(lambda, threshold) {
            const k = Math.floor(threshold);
            const pUnderOrEqual = poissonCDF(lambda, k);
            const pOver = Math.max(0.0001, Math.min(0.9999, 1 - pUnderOrEqual));
            return pOver * 100;
        }

        function calcFairOdds(probPercent) {
            if (probPercent <= 0.1) return 99.99;
            return 100 / probPercent;
        }

        // LocalStorage
        function loadTeamsFromStorage() {
            try {
                const saved = localStorage.getItem('statscalcio_pro_v2_data');
                if (saved) return JSON.parse(saved);
            } catch (e) {
                console.warn('LocalStorage non disponibile', e);
            }
            return JSON.parse(JSON.stringify(DEFAULT_TEAMS));
        }

        function saveTeamsToStorage() {
            try {
                localStorage.setItem('statscalcio_pro_v2_data', JSON.stringify(teamsData));
            } catch (e) {
                console.warn('Errore salvataggio localStorage', e);
            }
        }

        function getProcessedData(ignoreFilters = false) {
            const league = ignoreFilters ? 'ALL' : document.getElementById('leagueFilter').value;
            const period = document.getElementById('periodFilter').value;
            const search = ignoreFilters ? '' : document.getElementById('searchInput').value.trim().toLowerCase();

            return teamsData
                .filter(t => (league === 'ALL' || t.league === league))
                .filter(t => t.name.toLowerCase().includes(search))
                .map(t => {
                    const stats = period === 'season' ? t.season : t.last5;
                    const matches = Math.max(1, Number(stats.matches));
                    const shotsTotal = Number(stats.shots);
                    const cornersTotal = Number(stats.corners);
                    const shotsAvg = shotsTotal / matches;
                    const cornersAvg = cornersTotal / matches;

                    const probShots = probOver(shotsAvg * 2, currentThreshold);
                    const probCorners = probOver(cornersAvg * 2, currentThreshold);
                    const probCombo = (probShots / 100) * (probCorners / 100) * 100;
                    const fairOdds = calcFairOdds(probCombo);

                    return {
                        id: t.id, name: t.name, league: t.league,
                        matches, shotsTotal, shotsAvg, cornersTotal, cornersAvg,
                        probShots, probCorners, probCombo, fairOdds, raw: t
                    };
                });
        }

        function showToast(msg) {
            const toast = document.getElementById('toast');
            document.getElementById('toastMessage').textContent = msg;
            toast.classList.remove('hidden');
            toast.classList.add('flex');
            setTimeout(() => {
                toast.classList.add('hidden');
                toast.classList.remove('flex');
            }, 2800);
        }

        function getLeagueBadge(league) {
            switch (league) {
                case 'Serie A': return 'bg-emerald-500/15 text-emerald-400 border-emerald-500/30';
                case 'Premier League': return 'bg-blue-500/15 text-blue-400 border-blue-500/30';
                case 'La Liga': return 'bg-amber-500/15 text-amber-400 border-amber-500/30';
                case 'Bundesliga': return 'bg-rose-500/15 text-rose-400 border-rose-500/30';
                case 'Ligue 1': return 'bg-purple-500/15 text-purple-400 border-purple-500/30';
                default: return 'bg-slate-700/40 text-slate-300 border-slate-600/40';
            }
        }

        function getLeagueColor(league) {
            switch (league) {
                case 'Serie A': return '#10b981';
                case 'Premier League': return '#3b82f6';
                case 'La Liga': return '#f59e0b';
                case 'Bundesliga': return '#f43f5e';
                case 'Ligue 1': return '#a855f7';
                default: return '#94a3b8';
            }
        }

        function getProbBadge(prob, isCombo = false) {
            const high = isCombo ? 45 : 65;
            const med = isCombo ? 25 : 45;
            if (prob >= high) return 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30';
            if (prob >= med) return 'bg-amber-500/15 text-amber-300 border-amber-500/30';
            return 'bg-slate-700/40 text-blue-300 border-slate-600/50';
        }

        function updateThresholdLabels() {
            document.querySelectorAll('.threshold-label').forEach(el => el.textContent = `Over ${currentThreshold}`);
            document.querySelectorAll('.threshold-short').forEach(el => el.textContent = `O${currentThreshold}`);
        }

        function updateDashboard() {
            updateThresholdLabels();
            const data = getProcessedData();
            updateKPIs(data);
            updateCharts(data);
            updateTable(data);
            updateSimulator();
        }

        function updateKPIs(data) {
            if (data.length === 0) {
                ['kpiTopShotsTeam','kpiTopCornersTeam','kpiTopComboTeam'].forEach(id => document.getElementById(id).textContent = '--');
                ['kpiTopShotsVal','kpiTopCornersVal'].forEach(id => document.getElementById(id).textContent = '0.00');
                ['kpiTopComboVal','kpiAvgCombo'].forEach(id => document.getElementById(id).textContent = '0.0%');
                document.getElementById('kpiTopComboOdds').textContent = 'Quota --';
                document.getElementById('kpiAvgComboOdds').textContent = 'Q. --';
                return;
            }

            const topShots = [...data].sort((a, b) => b.shotsAvg - a.shotsAvg)[0];
            const topCorners = [...data].sort((a, b) => b.cornersAvg - a.cornersAvg)[0];
            const topCombo = [...data].sort((a, b) => b.probCombo - a.probCombo)[0];
            const avgCombo = data.reduce((sum, item) => sum + item.probCombo, 0) / data.length;

            document.getElementById('kpiTopShotsTeam').textContent = `${topShots.name} (${topShots.league})`;
            document.getElementById('kpiTopShotsVal').textContent = topShots.shotsAvg.toFixed(2);
            document.getElementById('kpiTopShotsProb').textContent = `${topShots.probShots.toFixed(1)}% O${currentThreshold}`;

            document.getElementById('kpiTopCornersTeam').textContent = `${topCorners.name} (${topCorners.league})`;
            document.getElementById('kpiTopCornersVal').textContent = topCorners.cornersAvg.toFixed(2);
            document.getElementById('kpiTopCornersProb').textContent = `${topCorners.probCorners.toFixed(1)}% O${currentThreshold}`;

            document.getElementById('kpiTopComboTeam').textContent = `${topCombo.name} (${topCombo.league})`;
            document.getElementById('kpiTopComboVal').textContent = `${topCombo.probCombo.toFixed(1)}%`;
            document.getElementById('kpiTopComboOdds').textContent = `Quota ${topCombo.fairOdds.toFixed(2)}`;

            document.getElementById('kpiAvgCombo').textContent = `${avgCombo.toFixed(1)}%`;
            document.getElementById('kpiAvgComboOdds').textContent = `Q. ${calcFairOdds(avgCombo).toFixed(2)}`;

            const leagueText = document.getElementById('leagueFilter').value === 'ALL' ? 'Top 5 Europa' : document.getElementById('leagueFilter').value;
            document.getElementById('kpiAvgComboSub').textContent = `Media su ${data.length} squadre (${leagueText})`;
        }

        function updateCharts(data) {
            Chart.defaults.color = '#94a3b8';
            Chart.defaults.font.family = 'Inter, sans-serif';
            const commonGrid = { color: 'rgba(148, 163, 184, 0.1)' };

            const top10Combo = [...data].sort((a, b) => b.probCombo - a.probCombo).slice(0, 10);
            if (charts.comparison) charts.comparison.destroy();
            charts.comparison = new Chart(document.getElementById('comparisonChart'), {
                type: 'bar',
                data: {
                    labels: top10Combo.map(t => t.name),
                    datasets: [
                        {
                            label: `% Over ${currentThreshold} Tiri in Porta`,
                            data: top10Combo.map(t => Number(t.probShots.toFixed(1))),
                            backgroundColor: 'rgba(16, 185, 129, 0.85)',
                            hoverBackgroundColor: '#10b981',
                            borderRadius: 5,
                        },
                        {
                            label: `% Over ${currentThreshold} Corner`,
                            data: top10Combo.map(t => Number(t.probCorners.toFixed(1))),
                            backgroundColor: 'rgba(59, 130, 246, 0.85)',
                            hoverBackgroundColor: '#3b82f6',
                            borderRadius: 5,
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { position: 'top', labels: { boxWidth: 12, usePointStyle: true } },
                        tooltip: {
                            backgroundColor: '#0f172a',
                            borderColor: '#334155',
                            borderWidth: 1,
                            padding: 10,
                            callbacks: { label: (ctx) => `${ctx.dataset.label}: ${ctx.raw}%` }
                        }
                    },
                    scales: {
                        y: { beginAtZero: true, max: 100, grid: commonGrid, ticks: { callback: v => v + '%' } },
                        x: { grid: { display: false }, ticks: { maxRotation: 35, minRotation: 0 } }
                    }
                }
            });

            const scatterPoints = data.map(t => ({
                x: Number(t.shotsAvg.toFixed(2)),
                y: Number(t.cornersAvg.toFixed(2)),
                r: Math.max(5, Math.min(18, t.probCombo / 4)),
                team: t.name,
                league: t.league,
                combo: t.probCombo.toFixed(1),
                odds: t.fairOdds.toFixed(2)
            }));

            if (charts.scatter) charts.scatter.destroy();
            charts.scatter = new Chart(document.getElementById('scatterChart'), {
                type: 'bubble',
                data: {
                    datasets: [{
                        label: 'Squadre',
                        data: scatterPoints,
                        backgroundColor: scatterPoints.map(p => getLeagueColor(p.league) + 'cc'),
                        borderColor: '#0f172a',
                        borderWidth: 1.5
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { display: false },
                        tooltip: {
                            backgroundColor: '#0f172a',
                            borderColor: '#334155',
                            borderWidth: 1,
                            padding: 12,
                            callbacks: {
                                label: function(ctx) {
                                    const p = ctx.raw;
                                    return [
                                        `${p.team} (${p.league})`,
                                        `Tiri/pg: ${p.x} | Corner/pg: ${p.y}`,
                                        `Combo O${currentThreshold}: ${p.combo}% (Q. ${p.odds})`
                                    ];
                                }
                            }
                        }
                    },
                    scales: {
                        x: { title: { display: true, text: 'Media Tiri in Porta / Partita', color: '#10b981', font: { weight: '600' } }, grid: commonGrid },
                        y: { title: { display: true, text: 'Media Corner / Partita', color: '#3b82f6', font: { weight: '600' } }, grid: commonGrid }
                    }
                }
            });
        }

        function populateSimulatorSelects() {
            const homeSel = document.getElementById('simHomeTeam');
            const awaySel = document.getElementById('simAwayTeam');
            const prevHome = homeSel.value;
            const prevAway = awaySel.value;

            const sortedTeams = [...teamsData].sort((a, b) => a.name.localeCompare(b.name));
            const optionsHtml = sortedTeams.map(t => `<option value="${t.id}">${t.name} (${t.league})</option>`).join('');

            homeSel.innerHTML = optionsHtml;
            awaySel.innerHTML = optionsHtml;

            if (prevHome && teamsData.some(t => t.id === prevHome)) homeSel.value = prevHome;
            else if (teamsData.length > 0) homeSel.value = teamsData[0].id;

            if (prevAway && teamsData.some(t => t.id === prevAway)) awaySel.value = prevAway;
            else if (teamsData.length > 7) awaySel.value = teamsData[7].id;
        }

        function updateSimulator() {
            const allProcessed = getProcessedData(true);
            const home = allProcessed.find(t => t.id === document.getElementById('simHomeTeam').value);
            const away = allProcessed.find(t => t.id === document.getElementById('simAwayTeam').value);
            if (!home || !away) return;

            const expShots = home.shotsAvg + away.shotsAvg;
            const expCorners = home.cornersAvg + away.cornersAvg;

            const pShots = probOver(expShots, currentThreshold);
            const pCorners = probOver(expCorners, currentThreshold);
            const pCombo = (pShots / 100) * (pCorners / 100) * 100;
            const fairOdds = calcFairOdds(pCombo);

            document.getElementById('simExpShots').textContent = expShots.toFixed(2);
            document.getElementById('simProbShots').textContent = `${pShots.toFixed(1)}%`;

            document.getElementById('simExpCorners').textContent = expCorners.toFixed(2);
            document.getElementById('simProbCorners').textContent = `${pCorners.toFixed(1)}%`;

            document.getElementById('simProbCombo').textContent = `${pCombo.toFixed(1)}%`;
            document.getElementById('simFairOdds').textContent = fairOdds.toFixed(2);
        }

        function updateTable(data) {
            const tbody = document.getElementById('tableBody');
            const emptyState = document.getElementById('emptyState');

            if (data.length === 0) {
                tbody.innerHTML = '';
                emptyState.classList.remove('hidden');
                return;
            }
            emptyState.classList.add('hidden');

            const sorted = [...data].sort((a, b) => {
                let valA = a[currentSort.key];
                let valB = b[currentSort.key];
                if (typeof valA === 'string') {
                    return currentSort.dir === 'asc' ? valA.localeCompare(valB) : valB.localeCompare(valA);
                }
                return currentSort.dir === 'asc' ? valA - valB : valB - valA;
            });

            document.querySelectorAll('th[data-sort]').forEach(th => {
                th.classList.remove('active-sort');
                if (th.dataset.sort === currentSort.key) th.classList.add('active-sort');
            });

            tbody.innerHTML = sorted.map((t, index) => `
                <tr class="hover:bg-slate-800/50 transition group">
                    <td class="px-4 py-3 text-center font-semibold text-slate-500">${index + 1}</td>
                    <td class="px-4 py-3 font-bold text-white whitespace-nowrap">${t.name}</td>
                    <td class="px-4 py-3 hidden md:table-cell">
                        <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium border ${getLeagueBadge(t.league)}">
                            ${t.league}
                        </span>
                    </td>
                    <td class="px-4 py-3 text-right text-slate-200 font-medium">${t.shotsAvg.toFixed(2)}</td>
                    <td class="px-4 py-3 text-center">
                        <span class="inline-flex items-center px-2.5 py-0.5 rounded-lg border text-xs font-bold ${getProbBadge(t.probShots)}">
                            ${t.probShots.toFixed(1)}%
                        </span>
                    </td>
                    <td class="px-4 py-3 text-right text-slate-200 font-medium">${t.cornersAvg.toFixed(2)}</td>
                    <td class="px-4 py-3 text-center">
                        <span class="inline-flex items-center px-2.5 py-0.5 rounded-lg border text-xs font-bold ${getProbBadge(t.probCorners)}">
                            ${t.probCorners.toFixed(1)}%
                        </span>
                    </td>
                    <td class="px-4 py-3 text-center">
                        <span class="inline-flex items-center px-2.5 py-1 rounded-lg border text-xs font-extrabold ${getProbBadge(t.probCombo, true)}">
                            ${t.probCombo.toFixed(1)}%
                        </span>
                    </td>
                    <td class="px-4 py-3 text-center font-bold text-amber-300">
                        ${t.fairOdds.toFixed(2)}
                    </td>
                    <td class="px-4 py-3 text-center">
                        <button onclick="openEditModal('${t.id}')" title="Modifica dati" class="p-1.5 rounded-lg text-slate-400 hover:text-emerald-400 hover:bg-slate-800 transition">
                            <i data-lucide="edit-2" class="w-4 h-4"></i>
                        </button>
                    </td>
                </tr>
            `).join('');

            lucide.createIcons();
        }

        const modal = document.getElementById('customDataModal');
        const form = document.getElementById('customDataForm');

        function openModal() {
            modal.classList.remove('hidden');
            modal.classList.add('flex');
        }

        function closeModal() {
            modal.classList.add('hidden');
            modal.classList.remove('flex');
            form.reset();
            document.getElementById('editTeamId').value = '';
            document.getElementById('modalTitle').innerHTML = `<i data-lucide="database" class="w-5 h-5 text-emerald-400"></i> Aggiungi / Modifica Squadra`;
            lucide.createIcons();
        }

        window.openEditModal = function(id) {
            const team = teamsData.find(t => t.id === id);
            if (!team) return;
            document.getElementById('editTeamId').value = team.id;
            document.getElementById('inputName').value = team.name;
            document.getElementById('inputLeague').value = team.league;
            document.getElementById('inputSeasonMatches').value = team.season.matches;
            document.getElementById('inputSeasonShots').value = team.season.shots;
            document.getElementById('inputSeasonCorners').value = team.season.corners;
            document.getElementById('inputLast5Shots').value = team.last5.shots;
            document.getElementById('inputLast5Corners').value = team.last5.corners;
            document.getElementById('modalTitle').innerHTML = `<i data-lucide="edit-3" class="w-5 h-5 text-blue-400"></i> Modifica ${team.name}`;
            lucide.createIcons();
            openModal();
        };

        form.addEventListener('submit', (e) => {
            e.preventDefault();
            const editId = document.getElementById('editTeamId').value;
            const newTeamObj = {
                id: editId || 'custom_' + Date.now(),
                name: document.getElementById('inputName').value.trim(),
                league: document.getElementById('inputLeague').value,
                season: {
                    matches: Number(document.getElementById('inputSeasonMatches').value),
                    shots: Number(document.getElementById('inputSeasonShots').value),
                    corners: Number(document.getElementById('inputSeasonCorners').value),
                },
                last5: {
                    matches: 5,
                    shots: Number(document.getElementById('inputLast5Shots').value),
                    corners: Number(document.getElementById('inputLast5Corners').value),
                }
            };

            if (editId) {
                const idx = teamsData.findIndex(t => t.id === editId);
                if (idx !== -1) teamsData[idx] = newTeamObj;
                showToast(`Dati di ${newTeamObj.name} aggiornati!`);
            } else {
                teamsData.push(newTeamObj);
                showToast(`${newTeamObj.name} aggiunta alla dashboard!`);
            }

            saveTeamsToStorage();
            closeModal();
            populateSimulatorSelects();
            updateDashboard();
        });

        // Event Listeners
        document.getElementById('leagueFilter').addEventListener('change', updateDashboard);
        document.getElementById('periodFilter').addEventListener('change', updateDashboard);
        document.getElementById('searchInput').addEventListener('input', updateDashboard);
        document.getElementById('simHomeTeam').addEventListener('change', updateSimulator);
        document.getElementById('simAwayTeam').addEventListener('change', updateSimulator);

        document.querySelectorAll('.threshold-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                currentThreshold = parseFloat(btn.dataset.threshold);
                document.querySelectorAll('.threshold-btn').forEach(b => {
                    b.classList.remove('bg-emerald-600', 'text-white', 'shadow');
                    b.classList.add('text-slate-400');
                });
                btn.classList.add('bg-emerald-600', 'text-white', 'shadow');
                btn.classList.remove('text-slate-400');
                updateDashboard();
            });
        });

        document.getElementById('openModalBtn').addEventListener('click', openModal);
        document.getElementById('closeModalBtn').addEventListener('click', closeModal);
        document.getElementById('cancelModalBtn').addEventListener('click', closeModal);
        modal.addEventListener('click', (e) => { if (e.target === modal) closeModal(); });

        document.getElementById('resetDataBtn').addEventListener('click', () => {
            teamsData = JSON.parse(JSON.stringify(DEFAULT_TEAMS));
            saveTeamsToStorage();
            populateSimulatorSelects();
            updateDashboard();
            showToast('Dati dimostrativi ripristinati!');
        });

        document.querySelectorAll('th[data-sort]').forEach(th => {
            th.addEventListener('click', () => {
                const key = th.dataset.sort;
                if (currentSort.key === key) {
                    currentSort.dir = currentSort.dir === 'desc' ? 'asc' : 'desc';
                } else {
                    currentSort.key = key;
                    currentSort.dir = (key === 'name' || key === 'league' || key === 'fairOdds') ? 'asc' : 'desc';
                }
                updateTable(getProcessedData());
            });
        });

        // Caricamento automatico opzionale di ./data.json
        async function tryLoadExternalData() {
            try {
                const res = await fetch('./data.json', { cache: 'no-store' });
                if (!res.ok) return;
                const externalData = await res.json();
                if (Array.isArray(externalData) && externalData.length > 0) {
                    teamsData = externalData;
                    saveTeamsToStorage();
                    populateSimulatorSelects();
                    updateDashboard();
                    showToast(`Dati live caricati da data.json (${externalData.length} squadre)!`);
                }
            } catch (e) {
                // Nessun data.json trovato: continua con i dati salvati/demo
            }
        }

        // Gestione Importa JSON manuale
        document.getElementById('importJsonInput').addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (!file) return;
            const reader = new FileReader();
            reader.onload = (ev) => {
                try {
                    const parsed = JSON.parse(ev.target.result);
                    if (!Array.isArray(parsed) || parsed.length === 0) {
                        throw new Error('Formato non valido');
                    }
                    teamsData = parsed;
                    saveTeamsToStorage();
                    populateSimulatorSelects();
                    updateDashboard();
                    showToast(`Importate ${parsed.length} squadre con successo!`);
                } catch (err) {
                    showToast('Errore: il file JSON non ha il formato corretto.');
                }
                e.target.value = '';
            };
            reader.readAsText(file);
        });

        // Inizializzazione
        window.onload = function() {
            lucide.createIcons();
            populateSimulatorSelects();
            updateDashboard();
            tryLoadExternalData();
        };
    </script>
</body>
</html>
