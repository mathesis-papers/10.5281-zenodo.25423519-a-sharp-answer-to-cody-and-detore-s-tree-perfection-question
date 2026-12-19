A sharp answer to Cody and Detore's tree perfection question
Haobo Ma and Wenlin Zhang, revision 2, CC BY 4.0

Run these commands in the extracted directory.

    tectonic note.tex
    python3 check.py

Tectonic 0.17.0 builds note.pdf. The bibliography is in note.tex.
The checker uses the Python 3 standard library and requires assertions.

For Proposition 1, the checker enumerates 153 paths in the 17-vertex
tree and 716 four-element sets on those paths. It verifies a nine-vertex
clique, excludes a ten-vertex clique, excludes a three-coloring and checks
the four-coloring. For Theorem 2, it tests 139734 path splits over 2394
pairs with 3 <= k <= 30 and k-1 <= d <= 100.

The Lean file linked on page 4 proves treehood (tree), the two extrema
(clique_size and chromatic_size) and the negative answer to Question 6.7
(result). Sections 3 to 5 give written proofs of the general results.
