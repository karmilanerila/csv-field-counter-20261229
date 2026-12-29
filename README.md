# CSV field counter

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)

Counts CSV fields per line, honoring double-quoted sections. A
double-quote toggles the quoted flag wherever it stands; a doubled
double-quote inside quotes is one literal quote. The field count of a
line is one more than its commas outside quotes, so an empty line has
one field.
