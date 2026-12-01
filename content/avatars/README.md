# Avatars

The avatar pictures in this folder come from **いらすとや (Irasutoya)**, by Takashi Mifune:
https://www.irasutoya.com/

They are used under Irasutoya's terms of use (https://www.irasutoya.com/p/terms.html),
which allow free use of up to 20 illustrations in one project. This project uses 18.
They are not covered by this repository's licence.

The pictures were resized to 600 px WebP with `scripts/convert_avatars.py`.

- `colors.yaml`: each avatar's colour (and the order in the menu).
- `names.yaml`: each avatar's default name.
- `avatares.html`: a sheet with every avatar, its colour and name; rebuild it with
  `python content/avatars/avatares.py` after changing either file.
