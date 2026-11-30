"""pure_relations — Exact Zero-Float Multi-Epimorphic Relational, Algebraic, Geometric, Encoding & Physical-Incidence Engine."""
from __future__ import annotations

import importlib
from typing import Any

_EXPORTS: dict[str, tuple[str, str]] = {
    # _primitives
    "VOID": ("._primitives", "VOID"),
    "AtLeast": ("._primitives", "AtLeast"),
    "AtMost": ("._primitives", "AtMost"),
    "rref_Q": ("._primitives", "rref_Q"),
    "nullspace_Q": ("._primitives", "nullspace_Q"),
    "matmul_Q": ("._primitives", "matmul_Q"),
    "inv_Q": ("._primitives", "inv_Q"),
    "det_Q": ("._primitives", "det_Q"),
    "smith_normal_form_Z": ("._primitives", "smith_normal_form_Z"),
    "solve_diophantine_Z": ("._primitives", "solve_diophantine_Z"),
    "integral_homology_Z": ("._primitives", "integral_homology_Z"),
    # kernel
    "SplitEpimorphism": (".kernel", "SplitEpimorphism"),
    "Whole": (".kernel", "Whole"),
    "Nominal": (".kernel", "Nominal"),
    "Ordinal": (".kernel", "Ordinal"),
    "Temporal": (".kernel", "Temporal"),
    "Spatial": (".kernel", "Spatial"),
    "Causal": (".kernel", "Causal"),
    "Cardinal": (".kernel", "Cardinal"),
    "Differential": (".kernel", "Differential"),
    "Conditional": (".kernel", "Conditional"),
    "Conjunctival": (".kernel", "Conjunctival"),
    "Horizonal": (".kernel", "Horizonal"),
    "EpochJournal": (".kernel", "EpochJournal"),
    "SectionedInt": (".kernel", "SectionedInt"),
    "PairedEvidence": (".kernel", "PairedEvidence"),
    "EvidenceLedger": (".kernel", "EvidenceLedger"),
    "ArtifactStripper": (".kernel", "ArtifactStripper"),
    # dynamics_and_holonomy
    "ExactMarkovAnalyzer": (".dynamics_and_holonomy", "ExactMarkovAnalyzer"),
    "RationalSymplecticStepper": (".dynamics_and_holonomy", "RationalSymplecticStepper"),
    "RefinementHolonomy": (".dynamics_and_holonomy", "RefinementHolonomy"),
    "StochasticAndMetricSystems": (".dynamics_and_holonomy", "StochasticAndMetricSystems"),
    # algebra_and_geometry
    "AlgebraicStructures": (".algebra_and_geometry", "AlgebraicStructures"),
    "FormalAnalysisAndGeometry": (".algebra_and_geometry", "FormalAnalysisAndGeometry"),
    "RationalJet": (".algebra_and_geometry", "RationalJet"),
    "EllipticCurveFp": (".algebra_and_geometry", "EllipticCurveFp"),
    "HomologyStabilizerAndIdealEngine": (".algebra_and_geometry", "HomologyStabilizerAndIdealEngine"),
    "SymbolicDiscoveryEngine": (".algebra_and_geometry", "SymbolicDiscoveryEngine"),
    "TopologyAndDifferentialGeometryEngine": (".algebra_and_geometry", "TopologyAndDifferentialGeometryEngine"),
    "GaloisSheafLieAndNumberTheoryEngine": (".algebra_and_geometry", "GaloisSheafLieAndNumberTheoryEngine"),
    # incidence_and_codes
    "QuotientPhaseAndDirichletEngine": (".incidence_and_codes", "QuotientPhaseAndDirichletEngine"),
    "OperatorsAndNegativeField": (".incidence_and_codes", "OperatorsAndNegativeField"),
    "FiniteGeometryAndCyclicTransfers": (".incidence_and_codes", "FiniteGeometryAndCyclicTransfers"),
    "CyclotomicTransducerAndNumberEngine": (".incidence_and_codes", "CyclotomicTransducerAndNumberEngine"),
    "TraceAlgebraAndCombinatorialCodeEngine": (".incidence_and_codes", "TraceAlgebraAndCombinatorialCodeEngine"),
    "AliasingGraphCographicAndPrimalityEngine": (".incidence_and_codes", "AliasingGraphCographicAndPrimalityEngine"),
    "NominalAppositionAndResidualWordEngine": (".incidence_and_codes", "NominalAppositionAndResidualWordEngine"),
    # completion_info_and_logic
    "CertifiedInterval": (".completion_info_and_logic", "CertifiedInterval"),
    "CertifiedCompletionEngine": (".completion_info_and_logic", "CertifiedCompletionEngine"),
    "InformationAndCausationEngine": (".completion_info_and_logic", "InformationAndCausationEngine"),
    "FiniteCategory": (".completion_info_and_logic", "FiniteCategory"),
    "FunctorialityAndComputabilityEngine": (".completion_info_and_logic", "FunctorialityAndComputabilityEngine"),
    "LogicCategoryAndMechanismEngine": (".completion_info_and_logic", "LogicCategoryAndMechanismEngine"),
    # spectral_and_analysis
    "SpectralResponseAndRoutingEngine": (".spectral_and_analysis", "SpectralResponseAndRoutingEngine"),
    "BoundarySpectralAndPhysicalResponseEngine": (".spectral_and_analysis", "BoundarySpectralAndPhysicalResponseEngine"),
    "ContinuousEquipoiseAndCavitationEngine": (".spectral_and_analysis", "ContinuousEquipoiseAndCavitationEngine"),
    "ConstructiveLoewnerAndJacobiEngine": (".spectral_and_analysis", "ConstructiveLoewnerAndJacobiEngine"),
    "RealMeasureAndConcentrationEngine": (".spectral_and_analysis", "RealMeasureAndConcentrationEngine"),
    "ComplexAndHarmonicAnalysisEngine": (".spectral_and_analysis", "ComplexAndHarmonicAnalysisEngine"),
    "FunctionalAnalysisAndPDEEngine": (".spectral_and_analysis", "FunctionalAnalysisAndPDEEngine"),
    # ascii_sesscii_and_silicon
    "SiliconBitRoutingAndCarrierEngine": (".ascii_sesscii_and_silicon", "SiliconBitRoutingAndCarrierEngine"),
    "LingCodeScriptAndDissolutionEngine": (".ascii_sesscii_and_silicon", "LingCodeScriptAndDissolutionEngine"),
    "ScenePresentationAndStandardsEngine": (".ascii_sesscii_and_silicon", "ScenePresentationAndStandardsEngine"),
    "AsciiSessciiAndBoundaryEngine": (".ascii_sesscii_and_silicon", "AsciiSessciiAndBoundaryEngine"),
    # physical_constants
    "PositionalFoldingAndOpticsEngine": (".physical_constants", "PositionalFoldingAndOpticsEngine"),
    "PhysicalConstantIncidenceEngine": (".physical_constants", "PhysicalConstantIncidenceEngine"),
    # collatz_and_transport
    "PureOrderCarryBounceAndWalshEngine": (".collatz_and_transport", "PureOrderCarryBounceAndWalshEngine"),
    "CollatzCarryMatrixEngine": (".collatz_and_transport", "CollatzCarryMatrixEngine"),
    "CollatzAffineTransportEngine": (".collatz_and_transport", "CollatzAffineTransportEngine"),
    "ResidualTransportAndObstructionEngine": (".collatz_and_transport", "ResidualTransportAndObstructionEngine"),
    "HFieldAndTransportEngine": (".collatz_and_transport", "HFieldAndTransportEngine"),
    # terminology, timing, universal_transitions, misunderstandings, verify, cli
    "TerminologyTopologyEngine": (".terminology", "TerminologyTopologyEngine"),
    "TemporalRhythmAndChoreographyEngine": (".timing_rhythm_and_differentials", "TemporalRhythmAndChoreographyEngine"),
    "DifferentialSyndromeAndRetimingEngine": (".timing_rhythm_and_differentials", "DifferentialSyndromeAndRetimingEngine"),
    "UniversalTransitionBridgeEngine": (".universal_transitions", "UniversalTransitionBridgeEngine"),
    "MisunderstandingDiagnosticEngine": (".misunderstandings", "MisunderstandingDiagnosticEngine"),
    "run_verification": (".verify", "run_verification"),
    "_cli_main": (".cli", "_cli_main"),
}

PUBLIC_API: tuple[str, ...] = (
    "VOID", "AtLeast", "AtMost", "SplitEpimorphism", "CertifiedInterval", "Whole",
    "Nominal", "Ordinal", "Temporal", "Spatial", "Causal",
    "Cardinal", "Differential", "Conditional", "Conjunctival", "Horizonal",
    "EpochJournal", "SectionedInt", "PairedEvidence", "EvidenceLedger",
    "ExactMarkovAnalyzer", "RationalSymplecticStepper",
    "RefinementHolonomy", "ArtifactStripper",
    "AlgebraicStructures", "FormalAnalysisAndGeometry", "StochasticAndMetricSystems",
    "QuotientPhaseAndDirichletEngine", "OperatorsAndNegativeField",
    "HomologyStabilizerAndIdealEngine", "SymbolicDiscoveryEngine", "RationalJet", "EllipticCurveFp",
    "FiniteGeometryAndCyclicTransfers", "SpectralResponseAndRoutingEngine",
    "CyclotomicTransducerAndNumberEngine", "TraceAlgebraAndCombinatorialCodeEngine",
    "BoundarySpectralAndPhysicalResponseEngine",
    "SiliconBitRoutingAndCarrierEngine", "LingCodeScriptAndDissolutionEngine",
    "AliasingGraphCographicAndPrimalityEngine",
    "ContinuousEquipoiseAndCavitationEngine", "PureOrderCarryBounceAndWalshEngine",
    "ScenePresentationAndStandardsEngine",
    "AsciiSessciiAndBoundaryEngine", "PositionalFoldingAndOpticsEngine", "PhysicalConstantIncidenceEngine",
    "CertifiedCompletionEngine", "InformationAndCausationEngine",
    "FiniteCategory", "FunctorialityAndComputabilityEngine",
    "NominalAppositionAndResidualWordEngine", "ConstructiveLoewnerAndJacobiEngine",
    "CollatzCarryMatrixEngine", "CollatzAffineTransportEngine", "ResidualTransportAndObstructionEngine", "HFieldAndTransportEngine",
    "RealMeasureAndConcentrationEngine", "ComplexAndHarmonicAnalysisEngine",
    "FunctionalAnalysisAndPDEEngine", "TopologyAndDifferentialGeometryEngine",
    "GaloisSheafLieAndNumberTheoryEngine", "LogicCategoryAndMechanismEngine",
    "TerminologyTopologyEngine",
    "TemporalRhythmAndChoreographyEngine",
    "DifferentialSyndromeAndRetimingEngine",
    "UniversalTransitionBridgeEngine",
    "MisunderstandingDiagnosticEngine",
    "rref_Q", "nullspace_Q", "matmul_Q", "inv_Q", "det_Q",
    "smith_normal_form_Z", "solve_diophantine_Z", "integral_homology_Z",
)

__all__ = [*PUBLIC_API, "PUBLIC_API", "run_verification", "_cli_main"]


def __getattr__(name: str) -> Any:
    if name in _EXPORTS:
        mod_name, attr_name = _EXPORTS[name]
        mod = importlib.import_module(mod_name, __name__)
        val = getattr(mod, attr_name)
        globals()[name] = val
        return val
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(__all__))
