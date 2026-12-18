## Highlights

TrustMarkID stores the two ECC scheme bits and two type bits in the protected `sstt` prefix. The four type codes represent ASCII5, unsigned integers, ASCII6 and ASCII7. The scheme determines integer width. `BCH_SUPER` carries UInt36 and `BCH_4` carries UInt64.

## Installation

From the `v0.7.0` source tree, use Python 3.11 or newer and run `python -m pip install .` followed by `tmid --help`. The first image operation may download Adobe model P weights. A dry run needs no image or weights. The GitHub release distributes source without uploaded attachments.

## Interpretation and limits

TrustMarkID requires an exact match between the protected selector and the detected scheme. A mismatch in either or both bits yields `incompatible`. `check` exits 0 and `read` withholds the identifier and exits 1. Both measured commands retain the detected scheme and available BCH statistics. A mismatched saved copy fails embedding verification and counts as a detection for removal.

The check depends on the recovered prefix. It cannot correct the selector or authenticate an image. Adobe may fail to detect a mark or recover another valid frame.
