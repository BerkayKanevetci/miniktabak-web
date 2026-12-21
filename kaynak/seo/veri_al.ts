import { RECIPES } from '/home/user/minik-tabak/src/data/recipes';
import * as W from '/home/user/minik-tabak/src/data/weeks';
import * as D from '/home/user/minik-tabak/src/data/pregWeekDetail';
import * as MR from '/home/user/minik-tabak/src/data/momRecipes';
import * as PR from '/home/user/minik-tabak/src/data/pregRecipes';
import * as P from "/home/user/minik-tabak/src/data/pregnancy";
import { writeFileSync } from 'fs';
writeFileSync('/tmp/seo/data.json', JSON.stringify({ recipes: RECIPES, W, D, MR, PR, PW: P.PREG_WEEKS }, null, 0));
