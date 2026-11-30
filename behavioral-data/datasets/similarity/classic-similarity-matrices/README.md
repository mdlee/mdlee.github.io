# Classic similarity matrices

Pairwise similarity and proximity matrices collected for representation work, in the MATLAB files that used to be posted as one zip ([OSF `all.zip`](https://osf.io/a73eq)). The modeling routines that were bundled in that zip (MDS, additive clustering, and so on) are not included. The data files are.

`matrices.csv` is the index: one row per matrix, with the object count, `sigmaEmp` when the file has it, and the citation. `labels.csv` gives the object labels (1-based, in the order stored in `labs`). `pairs.csv` is the upper triangle of each matrix, `i < j`, with `similarity` from `s` and `proximity` from `d`.

The `.mat` files are unchanged. In each one:

- `n` is the number of objects
- `labs` labels the objects
- `s` is the symmetric matrix of normalised pairwise similarities
- `d` is the symmetric matrix of normalised pairwise proximities

Some files also have `sigma_emp`, an empirical estimate of the precision of those values. `animalnames*.mat`, `animalpictures*.mat`, `faces5.mat`, and `faces11.mat` also have `nsubj` and `sall` (the individual matrices). `kinship_kimrosenberg.mat` also has `raws` and `stds`. `cartoonfaces.mat` also has `shortlabs`. Those extra variables are left in the MATLAB file. `pairs.csv` uses the aggregate `s` and `d` only.

`similarity_dump.txt` is the text dump that came in the original zip.

A few things described on the old code-and-data page are not in the zip, so they are not here: `rectangles.mat` (Borg and Lingoes, 1987), `sounds_harbke.txt` (Colin Harbke), and the face bitmaps `faces.bmp` and `faces2.bmp`. The raw document similarities from Lee, Pincombe, and Welsh (2005) were a separate zip on `webfiles.uci.edu`, and that host did not resolve when this folder was assembled.

Where a filename below differs from the old page, the name here is the name in the zip.

## Matrices

- `abstractnumbers.mat`. Judgments of the numbers 0–9. Shepard, R. N., Kilpatrick, D. W., and Cunningham, J. P. (1975). The internal representation of numbers. *Cognitive Psychology*, 7, 82–138. Thanks to Josh Tenenbaum.
- `auditory.mat`. Auditory confusions of 25 letters (excluding “o”) and the digits 0–9. Kuennapas, T., and Janson, A-J. (1969). Multidimensional similarity of letters. *Perceptual and Motor Skills*, 28, 3–12.
- `bankwiring.mat`. A sociologist’s judgment of relationships among bank wiring workers. Roethlisberger, F. J., and Dickson, W. J. (1939). *Management and the worker*. Cambridge, MA: Harvard University Press.
- `colour.mat`. Judgments of 14 colours, specified by wavelength. Ekman, G. (1954). Dimensions of color vision. *The Journal of Psychology*, 38, 467–474. The old page called this `colours.mat`.
- `congress.mat`. Voting patterns of members of congress on environmental bills. Romesburg, H. C. (1984). *Cluster analysis for researchers*. Belmont, CA: Lifetime Learning Publications. The file has 15 objects; the old page said 14.
- `dotpatterns.mat`. Judgments of 17 dot patterns. Glushko, R. J. (1975). Pattern goodness and redundancy revisited: Multidimensional scaling and hierarchical cluster analysis. *Perception & Psychophysics*, 17, 158–162.
- `druguse.mat`. Reported adolescent use of 13 drug types. Huba, G. L., Wingard, J. A., and Bentler, P. M. (1981). A comparison of two latent variable causal models for adolescent drug use. *Journal of Personality and Social Psychology*, 40, 180–193.
- `flowerpots.mat`. Judgments of 16 drawings of flowerpots. Gati, I., and Tversky, A. (1982). Representations of qualitative and quantitative dimensions. *Journal of Experimental Psychology: Human Perception and Performance*, 8, 325–340.
- `fruits.mat`. Judgments of 21 fruits. Tversky, A., and Hutchinson, J. W. (1986). Nearest neighbor analysis of psychological spaces. *Psychological Review*, 93, 3–22.
- `letters.mat`. Kindergarten children’s perceptual confusions among the 26 capital letters. Gibson, E. J., Osser, H., Schiff, W., and Smith, J. (1963). An analysis of critical features of letters, tested by a confusion matrix. Cooperative Research Project No. 639, U.S. Office of Education.
- `morsenumbers.mat` and `morseall.mat`. Confusions among Morse code numerals, and among numerals and letters. Rothkopf, E. Z. (1957). A measure of stimulus similarity and errors in some paired-associate learning tasks. *Journal of Experimental Psychology*, 53, 94–101.
- `phonemes.mat`. Auditory confusions among 16 consonant phonemes. Miller, G. A., and Nicely, P. E. (1955). An analysis of perceptual confusions among some English consonants. *Journal of the Acoustical Society of America*, 27, 338–352.
- `risks.mat`. Judgments of 18 risks. Johnson, E. J., and Tversky, A. (1984). Representations of perceptions of risks. *Journal of Experimental Psychology: General*, 113, 55–70.

These also contain `sigma_emp`:

- `country_robinsonhefner.mat`. Judgments, in 1967, of 17 countries. Robinson, J. P., and Hefner, R. (1967). Multidimensional differences in public and academic perceptions of nations. *Journal of Personality and Social Psychology*, 7, 251–259.
- `rectangle_kruschke.mat`. Judgments of 8 rectangles with interior line segments. Kruschke, J. K. (1993). Human category learning: Implications for backpropagation models. *Connection Science*, 5, 3–36. The old page called this `rectangles_kruschke.mat`.
- `kinship_kimrosenberg.mat`. Judgments of 15 kinship terms. Rosenberg, S., and Kim, M. P. (1975). The method of sorting as a data-generating procedure in multivariate research. *Multivariate Behavioral Research*, 10, 489–502. The old page called this `kinship_rosenbergkim.mat`.
- Romney, A. K., Brewer, D. D., and Batchelder, W. H. (1993). Predicting clustering from semantic structure. *Psychological Science*, 4, 28–34. Thanks to Devon Brewer. Twenty-one names in each file: `birds_romney.mat`, `clothing_romney.mat`, `clothing2_romney.mat`, `fish_romney.mat`, `fruit_romney.mat`, `fruit2_romney.mat`, `furniture_romney.mat`, `furniture2_romney.mat`, `nonsense_romney.mat`, `sport_romney.mat`, `tools_romney.mat`, `toys_romney.mat`, `vegetables_romney.mat`, `vegetables2_romney.mat`, `vehicles_romney.mat`, `vehicles2_romney.mat`, `weapons_romney.mat`, `weapons2_romney.mat`.
- Supplied by Mark Steyvers; the filenames point at the sources: `lines_cohen.mat` (9 lines), `faces_busey.mat` (60 faces), `faces_steyvers.mat` (7 morphed faces), `sizeangle_treat.mat` (9 shapes varying in size and angle), `bodies_viken.mat` (24 bodies).
- `texturebrodatz_heaps.mat` (30 Brodatz textures) and `texturemit_heaps.mat` (24 MIT textures). Heaps, C., and Handel, S. (1999). Similarity and features of natural textures. *Journal of Experimental Psychology: Human Perception and Performance*, 25, 299–320.
- `textures.mat` was in the zip and is not described separately on the old page.
- `cartoonfaces.mat`, `countriessim.mat`, and `countriesdis.mat`. Navarro, D. J., and Lee, M. D. (2004). Common and distinctive features in stimulus representation: A modified version of the contrast model. *Psychonomic Bulletin & Review*, 11, 961–974. Also Navarro, D. J., and Lee, M. D. (2002). Commonalities and distinctions in featural stimulus representations. *Proceedings of the 24th Annual Conference of the Cognitive Science Society*, 685–690.
- `animalpictures5.mat`, `animalpictures11.mat`, `animalnames5.mat`, `animalnames11.mat`, `faces5.mat`, and `faces11.mat`. Unpublished similarity judgments collected by Michael Lee. Animals and faces were each judged as pictures or words, on a 5-point or an 11-point scale. These files keep the individual matrices in `sall`.
