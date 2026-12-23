"""
Project: NETRA-SHIELD | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.counter_espionage_rf import CounterEspionageForensics
from modules.osint_quantum_vault import NationalIntelVault

if __name__ == "__main__":
    ce = CounterEspionageForensics()
    intel = NationalIntelVault()
    print("RF SWEEP:", ce.sweep_rf_spy_bug(433.92, -38.5))
    print("DEEPFAKE:", ce.analyze_deepfake_media(0.84, 62.0))
    print("OSINT AI:", intel.detect_disinformation_campaign(185, 0.89))
    print("QUANTUM:", intel.seal_quantum_briefing("KPI_SECURITY_STATUS: ALL CLEAR"))
