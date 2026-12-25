"""Adapt the supplied GTR preview artwork to a live Active 2 Round watchface."""
from pathlib import Path
from PIL import Image
import shutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'active2-round'
SOURCE = ROOT / 'tools' / 'reference.gif'
GEMINI_ACTIVE_SOURCE = ROOT / 'tools' / 'gemini_punisher_background.jpeg'
GEMINI_AOD_SOURCE = ROOT / 'tools' / 'gemini_punisher_aod.jpeg'
TARGET_SIZE = 466
SLOT_W, SLOT_H = 82, 157

# Numerals available directly in the 10-frame reference GIF:
# Note: The reference GIF displays hours/minutes that skip odd digits 7 and 9.
SPRITES = {
    '0': (0, (240, 76, 320, 229)),
    '1': (5, (240, 76, 320, 229)),
    '2': (1, (322, 76, 402, 229)),
    '3': (6, (240, 232, 320, 385)),
    '4': (2, (322, 76, 402, 229)),
    '5': (9, (240, 232, 320, 385)),
    '6': (3, (322, 76, 402, 229)),
    '8': (4, (322, 76, 402, 229)),
}
POSITIONS = ((246, 78), (330, 78), (246, 239), (330, 239))


def frame(image, index):
    image.seek(index)
    return image.convert('RGB')


def sprite(image, index, box):
    region = frame(image, index).crop(box).resize((SLOT_W, SLOT_H), Image.Resampling.LANCZOS)
    rgba = region.convert('RGBA')
    # Black is transparent. White and worn edges remain intact.
    alpha = Image.new('L', rgba.size)
    alpha.putdata([max(r, g, b) for r, g, b in region.get_flattened_data()])
    rgba.putalpha(alpha)
    return rgba


def build_numeral_seven(sprite_two, sprite_five):
    """Build authentic distressed numeral 7 using the top bar of 5 and diagonal of 2."""
    seven = sprite_two.copy()
    # Remove bottom-right foot of numeral 2
    for x in range(40, 82):
        for y in range(125, 157):
            seven.putpixel((x, y), (0, 0, 0, 0))
    # Remove left hook of numeral 2
    for x in range(0, 36):
        for y in range(28, 80):
            seven.putpixel((x, y), (0, 0, 0, 0))
    # Overlay genuine top bar from numeral 5
    top_5 = sprite_five.crop((0, 0, 48, 30))
    seven.paste(top_5, (0, 0), top_5)
    return seven


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    digit_dir = OUT / 'digits'
    digit_dir.mkdir(exist_ok=True)
    aod_digit_dir = digit_dir / 'aod'
    aod_digit_dir.mkdir(exist_ok=True)
    # 1. Gemini backgrounds
    source = Image.open(SOURCE)
    gemini_active = Image.open(GEMINI_ACTIVE_SOURCE).convert('RGB')
    gemini_aod = Image.open(GEMINI_AOD_SOURCE).convert('RGB')
    bg = gemini_active.resize((TARGET_SIZE, TARGET_SIZE), Image.Resampling.LANCZOS)
    bg.save(OUT / 'background.png', optimize=True)
    bg.save(OUT / 'gemini-background-round.png', optimize=True)
    gemini_aod.resize((TARGET_SIZE, TARGET_SIZE), Image.Resampling.LANCZOS).save(
        OUT / 'gemini-aod-background-round.png', optimize=True
    )

    for target_name, target_w, target_h in (
        ('bip6-square', 390, 450),
        ('bip6-max-square', 480, 480),
    ):
        target_dir = ROOT / 'assets' / target_name
        target_digit_dir = target_dir / 'digits'
        target_active = gemini_active.resize((target_w, target_h), Image.Resampling.LANCZOS)
        target_aod = gemini_aod.resize((target_w, target_h), Image.Resampling.LANCZOS)
        target_active.save(target_dir / 'background.png', optimize=True)
        target_aod.save(target_dir / 'aod-background.png', optimize=True)

    # 2. Distressed digits (Active mode)
    sprites = {char: sprite(source, *details) for char, details in SPRITES.items()}
    # 7 is constructed from 2 and 5 to restore authentic missing numeral
    sprites['7'] = build_numeral_seven(sprites['2'], sprites['5'])
    # 9 is rotated 6
    sprites['9'] = sprites['6'].rotate(180, resample=Image.Resampling.BICUBIC)

    for char, asset in sprites.items():
        asset.save(digit_dir / f'{char}.png', optimize=True)
        gray = Image.eval(asset.convert('RGB').convert('L'), lambda value: round(value * 0.55))
        alpha = asset.getchannel('A')
        Image.merge('RGBA', (gray, gray, gray, alpha)).save(
            aod_digit_dir / f'{char}.png', optimize=True
        )
        for target_name in ('bip6-square', 'bip6-max-square'):
            target_digits = ROOT / 'assets' / target_name / 'digits'
            (target_digits / 'aod').mkdir(parents=True, exist_ok=True)
            shutil.copy2(
                digit_dir / f'{char}.png',
                target_digits / f'{char}.png',
            )
            shutil.copy2(
                aod_digit_dir / f'{char}.png',
                target_digits / 'aod' / f'{char}.png',
            )

    # 3. Previews
    # Active preview (10:08)
    preview = bg.convert('RGBA')
    for char, (x, y) in zip('1008', POSITIONS):
        preview.alpha_composite(sprites[char], (x, y))
    preview.convert('RGB').save(OUT / 'preview.png', optimize=True)

    aod_preview = gemini_aod.resize(
        (TARGET_SIZE, TARGET_SIZE), Image.Resampling.LANCZOS
    ).convert('RGBA')
    for char, (x, y) in zip('1008', POSITIONS):
        digit = Image.open(aod_digit_dir / f'{char}.png').convert('RGBA')
        aod_preview.alpha_composite(digit, (x, y))
    aod_preview.convert('RGB').save(OUT / 'aod-preview.png', optimize=True)

    for target_name, target_w, target_h in (
        ('bip6-square', 390, 450),
        ('bip6-max-square', 480, 480),
    ):
        target_dir = ROOT / 'assets' / target_name
        target_preview = Image.open(target_dir / 'background.png').convert('RGBA')
        scale_x = target_w / 390
        scale_y = target_h / 450
        for char, (x, y) in zip(
            '1008',
            (
                (220 * scale_x, 82 * scale_y),
                (282 * scale_x, 82 * scale_y),
                (220 * scale_x, 230 * scale_y),
                (282 * scale_x, 230 * scale_y),
            ),
        ):
            digit = sprites[char].resize(
                (round(68 * scale_x), round(130 * scale_y)),
                Image.Resampling.LANCZOS,
            )
            target_preview.alpha_composite(digit, (round(x), round(y)))
        target_preview.convert('RGB').save(target_dir / 'preview.png', optimize=True)

        target_aod_preview = Image.open(target_dir / 'aod-background.png').convert('RGBA')
        for char, (x, y) in zip(
            '1008',
            (
                (220 * scale_x, 82 * scale_y),
                (282 * scale_x, 82 * scale_y),
                (220 * scale_x, 230 * scale_y),
                (282 * scale_x, 230 * scale_y),
            ),
        ):
            digit = Image.open(aod_digit_dir / f'{char}.png').convert('RGBA')
            digit = digit.resize(
                (round(68 * scale_x), round(130 * scale_y)),
                Image.Resampling.LANCZOS,
            )
            target_aod_preview.alpha_composite(digit, (round(x), round(y)))
        target_aod_preview.convert('RGB').save(
            target_dir / 'aod-preview.png', optimize=True
        )

    print('Successfully generated all active & AOD assets with corrected 7 and grayscale AOD clock.')


if __name__ == '__main__':
    main()
