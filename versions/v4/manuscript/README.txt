Sharp orders for Hardin's two-defect recurrences on five-, six- and seven-row strips with horizontal and antidiagonal bonds

Haobo Ma and Wenlin Zhang, 28 December 2026. Note licensed under CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex twice.
The bibliography and all mathematical notation are in note.tex.

Run python3 verify.py with Python 3.9 or later, standard library only.
Compare with expected.txt. Each P and D lists coefficients in ascending
order, starting at degree zero. The checker gives exact integer vector
identities, scalar residuals and polynomial gcds over the field of 1009
elements. The written proof propagates the identities and proves minimality.
The last comparison uses R. H. Hardin's table, included as b229698.txt,
from https://oeis.org/A229698/b229698.txt (OEIS, CC BY-SA 4.0).

HardinA229698Strip.result proves the recurrence for the normalized
five-row count at every width 28+m for natural m. The same file's
finite_certificate proves initial and transition counts and a vector
identity. The written proof with finite calculations covers the sharp
orders and starting widths for both totals and continuation vectors,
including the six- and seven-row recurrences.
https://github.com/the-omega-institute/trureturing/blob/b49553d10fa7d124749c36dfcd24c77dbe305e47/D5/S3/StatisticalMechanics/Potts/StripDefectsWide/A229698/HardinA229698Strip.lean
