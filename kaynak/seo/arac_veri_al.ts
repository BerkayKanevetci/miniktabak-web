import { WHO_LMS } from '/home/user/minik-tabak/src/data/whoLms';
import { BABY_NAMES } from '/home/user/minik-tabak/src/data/extras';
import { writeFileSync } from 'fs';
writeFileSync('/home/user/miniktabak-web/kaynak/seo/arac-veri.json', JSON.stringify({ LMS: WHO_LMS, NAMES: BABY_NAMES }));
