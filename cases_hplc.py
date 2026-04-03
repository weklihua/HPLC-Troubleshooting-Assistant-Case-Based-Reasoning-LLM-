
CASES = [
    # 1) Baseline problems
    {
        "id": "1.2",
        "category": "Baseline problems",
        "problem_type": "baseline",
        "short_name": "Wavy / undulating baseline",
        "symptom_keywords": ["wavy baseline", "undulating baseline", "baseline ripple", "baseline drifting up/down"],
        "details": "Baseline appears wavy or undulating over time.",
        "actions": [
            "Check for lab temperature fluctuations near instrument.",
            "Stabilize room temperature; avoid HVAC drafts.",
            "Use a column oven for constant column temperature.",
            "Cover or shield RI/UV detector from drafts if applicable."
        ]
    },
    {
        "id": "1.3a",
        "category": "Baseline problems",
        "problem_type": "baseline",
        "short_name": "Baseline noise – air/solvent issue",
        "symptom_keywords": ["baseline noise", "noisy baseline", "irregular spikes", "regular spikes"],
        "details": "Baseline shows noise with regular or irregular spikes; suspected air or solvent issue.",
        "actions": [
            "Degas mobile phase thoroughly (online degasser, sonication, or vacuum).",
            "Use fresh, filtered HPLC-grade solvents.",
            "Verify proper mobile phase mixing and reservoir lines."
        ]
    },
    {
        "id": "1.3b",
        "category": "Baseline problems",
        "problem_type": "baseline",
        "short_name": "Baseline noise – detector issue",
        "symptom_keywords": ["baseline noise", "noise", "spikes", "detector"],
        "details": "Baseline noise potentially caused by detector problems.",
        "actions": [
            "Clean and purge detector flow cell.",
            "Check lamp condition and replace if near end-of-life.",
            "Adjust time constant/data rate to appropriate values.",
            "Ensure detector cell pressure limits are not exceeded."
        ]
    },
    {
        "id": "1.4",
        "category": "Baseline problems",
        "problem_type": "baseline",
        "short_name": "Disturbance at void time",
        "symptom_keywords": ["disturbance at void time", "spike near t0", "void time spike"],
        "details": "Baseline disturbance or spike at column void time.",
        "actions": [
            "Suspect air bubble in system.",
            "Degas solvents and purge the pump.",
            "Check all fittings for leaks that could introduce air."
        ]
    },

    # 2) Retention time problems
    {
        "id": "2.1",
        "category": "Retention time problems",
        "problem_type": "rt",
        "short_name": "Abrupt RT change",
        "symptom_keywords": ["abrupt retention time change", "sudden rt shift", "sudden rt change"],
        "details": "Sudden change in retention time from one run to the next.",
        "actions": [
            "Check for pump leaks and mixing errors.",
            "Replace pump seals if worn.",
            "Remove bubbles/cavitation by priming and purging.",
            "Verify mobile phase composition and pH are correct."
        ]
    },
    {
        "id": "2.2",
        "category": "Retention time problems",
        "problem_type": "rt",
        "short_name": "Gradual RT drift toward shorter RT",
        "symptom_keywords": ["gradual rt drift", "rt getting shorter", "rt decreases over time"],
        "details": "Retention times gradually shift toward shorter values over multiple injections.",
        "actions": [
            "Ensure sufficient column equilibration (≥10 column volumes, realistically ~30).",
            "Suspect column aging or contamination; flush/regenerate column.",
            "Use or replace guard column if heavily fouled."
        ]
    },
    {
        "id": "2.3a",
        "category": "Retention time problems",
        "problem_type": "rt",
        "short_name": "RT variability – pH near analyte pKa",
        "symptom_keywords": ["rt variability", "retention time variability", "ph near pka"],
        "details": "Run-to-run RT variability, possibly due to mobile phase pH near analyte pKa.",
        "actions": [
            "Adjust pH at least 1–2 units away from analyte pKa.",
            "Ensure buffer capacity is sufficient (e.g., 20–50 mM)."
        ]
    },
    {
        "id": "2.3b",
        "category": "Retention time problems",
        "problem_type": "rt",
        "short_name": "RT variability – on-line mixing",
        "symptom_keywords": ["rt variability", "mixing", "online mixing inconsistent"],
        "details": "Run-to-run RT variability possibly due to online mixing inconsistencies.",
        "actions": [
            "Compare to premixed mobile phase.",
            "Partially premix if needed.",
            "Avoid large swings between 100% aqueous and 100% organic."
        ]
    },
    {
        "id": "2.3c",
        "category": "Retention time problems",
        "problem_type": "rt",
        "short_name": "RT variability – column temperature",
        "symptom_keywords": ["rt variability", "column temperature", "temp unstable"],
        "details": "Retention time variability due to unstable column temperature.",
        "actions": [
            "Thermostat or insulate the column.",
            "Use a column oven for controlled temperature."
        ]
    },
    {
        "id": "2.4",
        "category": "Retention time problems",
        "problem_type": "rt",
        "short_name": "Sample / overload effects",
        "symptom_keywords": ["sample overload", "overload", "large injection", "capacity exceeded"],
        "details": "Retention effects from sample overload or solvent mismatch.",
        "actions": [
            "Reduce injected amount or use larger-ID column.",
            "Check that sample solvent is compatible with mobile phase (ideally dissolved in mobile phase)."
        ]
    },

    # 3) Peak shape problems
    {
        "id": "3.1a",
        "category": "Peak shape problems",
        "problem_type": "peak_shape",
        "short_name": "Peak fronting – void/channeling",
        "symptom_keywords": ["peak fronting", "fronting", "void", "channeling"],
        "details": "Peak fronting caused by column void or channeling.",
        "actions": [
            "Inspect for column voids or channeling.",
            "Replace column if void/channeling is confirmed."
        ]
    },
    {
        "id": "3.1b",
        "category": "Peak shape problems",
        "problem_type": "peak_shape",
        "short_name": "Peak fronting – overload",
        "symptom_keywords": ["peak fronting", "fronting", "overload"],
        "details": "Peak fronting associated with column overload.",
        "actions": [
            "Use a higher-capacity stationary phase or larger-ID column.",
            "Decrease injected amount or dilute the sample.",
            "Ensure sample is dissolved in mobile phase.",
            "Clean or replace guard column as needed."
        ]
    },
    {
        "id": "3.2a",
        "category": "Peak shape problems",
        "problem_type": "peak_shape",
        "short_name": "Peak tailing – extra-column effects",
        "symptom_keywords": ["peak tailing", "tailing", "early peaks tail"],
        "details": "Early peaks tail more, suggesting extra-column band broadening.",
        "actions": [
            "Shorten and properly tighten tubing.",
            "Use low-dead-volume fittings.",
            "Check detector cell volume and tubing connections."
        ]
    },
    {
        "id": "3.2b",
        "category": "Peak shape problems",
        "problem_type": "peak_shape",
        "short_name": "Peak tailing – secondary interactions",
        "symptom_keywords": ["peak tailing", "late peaks tail", "secondary interactions", "chelation"],
        "details": "Tailing due to secondary interactions or column chemistry issues.",
        "actions": [
            "For basic analytes: add competing base (e.g., TEA), lower pH, or increase buffer strength.",
            "Use base-deactivated or polymeric column for strong silanol interactions.",
            "For chelation: use low-metal silica or add EDTA.",
            "For high pH/temperature: switch to polymeric/sterically protected phase; keep temperature < 50 °C.",
            "Make sure mobile phase pH is ≥1 unit away from analyte pKa.",
            "Check for blocked frit or inlet void; replace frit; avoid pressure shocks."
        ]
    },
    {
        "id": "3.3",
        "category": "Peak shape problems",
        "problem_type": "peak_shape",
        "short_name": "Broad peaks / loss of efficiency",
        "symptom_keywords": ["broad peaks", "loss of efficiency", "wide peaks"],
        "details": "Broad peaks or loss of efficiency due to sample/column/extra-column issues.",
        "actions": [
            "Check if sample solvent is stronger than initial mobile phase; match or reduce strength.",
            "Reduce injection volume and confirm analyte solubility (test tube check).",
            "Reverse-flush or regenerate column; replace guard/inlet frit if fouled.",
            "Raise oven temperature moderately per column limits.",
            "Verify data rate and detector time constant are appropriate.",
            "Minimize extra-column volume with shorter/smaller-ID capillaries and small detector cell; fix leaks."
        ]
    },
    {
        "id": "3.4",
        "category": "Peak shape problems",
        "problem_type": "peak_shape",
        "short_name": "Split / double peaks",
        "symptom_keywords": ["split peaks", "double peaks"],
        "details": "Peaks appear split or double.",
        "actions": [
            "Check injector, loop, and fittings for dead volume; reseat or replace.",
            "Verify sample plug shape and injection performance.",
            "Improve solvent match between sample and mobile phase.",
            "Reduce injection volume if precipitation/on-column effects are suspected."
        ]
    },

    # 4) Ghost peaks / carryover
    {
        "id": "4.1",
        "category": "Ghost peaks / carryover",
        "problem_type": "ghost",
        "short_name": "Blank injections show peaks",
        "symptom_keywords": ["ghost peaks", "carryover", "blank shows peaks"],
        "details": "Blank injections show peaks (carryover or contamination).",
        "actions": [
            "Suspect late-eluting components from previous runs; extend gradient to higher %B.",
            "Use strong wash solvents and flush the column thoroughly.",
            "Ensure samples are prepared in mobile phase and reduce injection volume if needed.",
            "Prepare fresh mobile phase with HPLC-grade solvents; keep reservoirs closed."
        ]
    },

    # 5) Pressure problems
    {
        "id": "5.1a",
        "category": "Pressure problems",
        "problem_type": "pressure",
        "short_name": "High backpressure – column-related",
        "symptom_keywords": ["high backpressure", "pressure spike", "high pressure"],
        "details": "High backpressure or spikes that normalize when column is removed.",
        "actions": [
            "Column or guard may be clogged or head fouled.",
            "Replace guard or inlet frit.",
            "Reverse-flush column if allowed by manufacturer.",
            "Filter samples and mobile phase to avoid particulates."
        ]
    },
    {
        "id": "5.1b",
        "category": "Pressure problems",
        "problem_type": "pressure",
        "short_name": "High backpressure – system-related",
        "symptom_keywords": ["high backpressure", "pressure spike", "no change when column removed"],
        "details": "High backpressure persists even when column is removed.",
        "actions": [
            "Upstream blockage suspected: in-line filter, check valves, rotor seal.",
            "Clean or replace clogged components.",
            "Verify solvent viscosity and temperature; ensure pressure is within detector cell limits."
        ]
    },

    # 6) Injection / leak problems
    {
        "id": "6.1",
        "category": "Injection / leak problems",
        "problem_type": "injection_leak",
        "short_name": "Leak at injection valve",
        "symptom_keywords": ["leak at injection valve", "autosampler leak", "valve leak"],
        "details": "Leak observed at injection valve.",
        "actions": [
            "Suspect worn or scratched rotor in injector.",
            "Replace rotor or injector components per vendor instructions."
        ]
    },
    {
        "id": "6.2",
        "category": "Injection / leak problems",
        "problem_type": "injection_leak",
        "short_name": "Leak at pump",
        "symptom_keywords": ["leak at pump", "pump leak"],
        "details": "Leak observed at pump.",
        "actions": [
            "Pump seal failure or scratched piston likely.",
            "Replace pump seal; inspect and clean/replace piston as needed."
        ]
    },

    # 7) Mobile phase quality & preparation
    {
        "id": "7.1",
        "category": "Mobile phase quality & preparation",
        "problem_type": "mobile_phase",
        "short_name": "Solvents and buffers",
        "symptom_keywords": ["mobile phase quality", "solvent quality", "buffer quality"],
        "details": "General prevention via proper solvent and buffer handling.",
        "actions": [
            "Use HPLC/LC-MS grade solvents and high-purity water.",
            "Prepare buffers fresh; filter through 0.45 µm (HPLC) or 0.22 µm (UHPLC).",
            "Optionally add ~100 ppm sodium azide to deter microbial growth (if compatible).",
            "Ensure buffer will not precipitate at high % organic."
        ]
    },
    {
        "id": "7.2",
        "category": "Mobile phase quality & preparation",
        "problem_type": "mobile_phase",
        "short_name": "Mixing and pH control",
        "symptom_keywords": ["pH control", "mobile phase pH", "mixing", "volume contraction"],
        "details": "Good practice for mobile phase mixing and pH.",
        "actions": [
            "Account for volume contraction when mixing solvents.",
            "Premix when helpful for degassing and consistent mixing.",
            "Choose buffer pKa ±1 of target pH.",
            "For ionizable analytes, set mobile phase pH ~2 units away from pKa when feasible."
        ]
    }
]
