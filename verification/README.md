# Reproduce the finite calculation

The script uses exact binomial counts and the averaged sector weights at an equal cut. It brackets the mean optimal tail by the common assignment's guaranteed mass and an averaged purity bound from Cauchy–Schwarz. These finite brackets can be wide. They check rank accounting without drawing an exponentially large Haar vector and do not verify the circuit lower bound.

Use Python 3.11 or later with assertions enabled. Run from the root of this repository.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output, allowing for rounding in final digits

```text
80 0.219572 0.424616
240 0.228116 0.42646
640 0.261447 0.332877
1600 0.262702 0.32767
Limiting probability 0.281851
```

[Calculation](check.py) · [Assumptions and analytical proofs](../science/README.md)
