# Network interpretation

## Keep quantities and signs straight

An S-parameter is a complex normalized incident/reflected-wave ratio at declared ports and references. It is not generically a voltage ratio. For equal real references:

- return loss is conventionally `-20 log10(|Sii|)`;
- insertion loss is conventionally `-20 log10(|Sji|)` for the selected forward path;
- an amplitude ratio in dB is `20 log10(|A2/A1|)`;
- a power ratio in dB is `10 log10(P2/P1)`.

Thus `S21 = -5 dB` magnitude corresponds to 5 dB conventional insertion loss, and -35 dB amplitude is about 1.78%. Preserve whether a plotted value is signed log magnitude or a positive loss.

## Properties are separate claims

- **Reciprocity:** for a properly referenced reciprocal network, corresponding transfer terms are equal within stated uncertainty. Passive networks can be nonreciprocal.
- **Passivity:** no excitation can extract net power from the network. Checking only individual magnitudes or column power sums is insufficient for a general multiport proof.
- **Causality:** the response is consistent with cause preceding effect over a sufficiently characterized band. A visually plausible impulse is not proof.

State which property should apply and why. Preserve tolerance, reference convention, calibration/model uncertainty and frequency band for every check.

## Diagnose a loss or notch

At each relevant frequency, compare input reflection, intended forward transmission, coupling or mode conversion to other accessible ports, and estimated dissipation. Track all ports under the same normalization. A notch may be mainly reflected energy, coupled energy, dissipative loss, a fixture/de-embedding artifact or insufficient band/conditioning; `S21` alone cannot distinguish these.

Correlate features with physical delay and geometry:

- use phase/group delay only over a meaningful unwrapped band;
- compare TDR/TDT location with propagation velocity and the shifted reference plane;
- inspect alternate fixture states or controlled geometry variants;
- treat an open-ended structure's resonance as a hypothesis until the full model supports it.

## Mixed-mode evidence

Record pair members, positive/negative polarity, near/far orientation, wave/power normalization, common-mode reference and ordering. Then name terms explicitly: differential reflection (`SDD11`), differential transmission (`SDD21` for the selected direction), common-mode transmission and differential/common conversion. Do not interchange odd/even modal impedance with differential/common impedance unless the chosen normalization establishes the relationship.

For an imbalance concern, connect the conversion result to an observable receiver or cable/common-mode requirement. A low differential skew does not by itself prove low mode conversion through an asymmetric launch.

## Measurement-to-impedance boundary

Reflection, series-through and shunt-through fixtures use different conversions and dynamic ranges. The 50-ohm two-port shunt-through relation `Z = 50*S21/(2*(1-S21))` is topology-specific; see [Keysight's impedance measurement procedure](https://helpfiles.keysight.com/csg/e5061b/quick_start_guide/impedance_measurement/measurement_procedure.htm). Require complex linear data, calibration planes, equal real references where the formula assumes them, fixture evidence and uncertainty before converting.
