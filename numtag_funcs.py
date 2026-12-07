"""مولّد تلقائياً — مكتبة numtag لـ APL.

مكتبة numtag للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية numtag، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUMTAG_FUNCS = {
    "نومتاج_تاجير_بلاك_من": "numtag.tagger.place_of",
    "نومتاج_تاجير_تاج_أرقام": "numtag.tagger.tag_numbers",
    "نومتاج_تاجير_تاج_ديجيت_رونس": "numtag.tagger.tag_digit_runs",
    "نومتاج_تاجير_تاج_ميكسيد_ميسوريس": "numtag.tagger.tag_mixed_measures",
    "نومتاج_تاجير_ريفيسيون": "numtag.tagger.revision",
    "نومتاج_تاجير_لانجواجيس": "numtag.tagger.languages",
    "نومتاج_توكينيز_بيريود_كويس": "numtag.tokenize.PeriodCues",
    "نومتاج_توكينيز_توكين": "numtag.tokenize.Token",
    "نومتاج_توكينيز_توكين_لينكس_إلى_بريفياوس": "numtag.tokenize.Token.links_to_previous",
    "نومتاج_توكينيز_توكين_نورم": "numtag.tokenize.Token.norm",
    "نومتاج_توكينيز_توكينيز": "numtag.tokenize.tokenize",
    "نومتاج_توكينيز_سكريبت": "numtag.tokenize.Script",
    "نومتاج_توكينيز_سكريبت_فولد": "numtag.tokenize.Script.fold",
    "نومتاج_توكينيز_سكريبت_ليكسيكون_فورمس": "numtag.tokenize.Script.lexicon_forms",
    "نومتاج_توكينيز_فولد": "numtag.tokenize.fold",
    "نومتاج_توكينيز_كومباوند_أجزاء": "numtag.tokenize.compound_parts",
    "نومتاج_جرامار_بارس": "numtag.grammar.Parse",
    "نومتاج_جرامار_جرامار": "numtag.grammar.Grammar",
    "نومتاج_جرامار_جرامار_أرقام": "numtag.grammar.Grammar.numbers",
    "نومتاج_جرامار_جرامار_بارتيكل_نهاية": "numtag.grammar.Grammar.particle_end",
    "نومتاج_جرامار_جرامار_بريفيكس": "numtag.grammar.Grammar.prefix",
    "نومتاج_جرامار_جرامار_تينس_ونيتس": "numtag.grammar.Grammar.tens_units",
    "نومتاج_جرامار_جرامار_جراوبس": "numtag.grammar.Grammar.groups",
    "نومتاج_جرامار_جرامار_ديجيت_ترتيبي": "numtag.grammar.Grammar.digit_ordinal",
    "نومتاج_جرامار_جرامار_ديسيمال_ديجيتس": "numtag.grammar.Grammar.decimal_digits",
    "نومتاج_جرامار_جرامار_ديسيمال_ذيل": "numtag.grammar.Grammar.decimal_tail",
    "نومتاج_جرامار_جرامار_دينوميناتور_أول_ذيل": "numtag.grammar.Grammar.denominator_first_tail",
    "نومتاج_جرامار_جرامار_ستارتس_رقم": "numtag.grammar.Grammar.starts_number",
    "نومتاج_جرامار_جرامار_سكال_فراكتيونس": "numtag.grammar.Grammar.scale_fractions",
    "نومتاج_جرامار_جرامار_سمال": "numtag.grammar.Grammar.small",
    "نومتاج_جرامار_جرامار_فراكتيون_ذيل": "numtag.grammar.Grammar.fraction_tail",
    "نومتاج_جرامار_جرامار_فراكتيون_من_سكال": "numtag.grammar.Grammar.fraction_of_scale",
    "نومتاج_جرامار_جرامار_فراكتيون_من_كوليكتيف": "numtag.grammar.Grammar.fraction_of_collective",
    "نومتاج_جرامار_جرامار_فراكتيونس": "numtag.grammar.Grammar.fractions",
    "نومتاج_جرامار_جرامار_كاردينال_كاونتس": "numtag.grammar.Grammar.cardinal_counts",
    "نومتاج_جرامار_جرامار_كاردينالس": "numtag.grammar.Grammar.cardinals",
    "نومتاج_جرامار_جرامار_كاس_فراكتيون_ذيل": "numtag.grammar.Grammar.case_fraction_tail",
    "نومتاج_جرامار_جرامار_كاونتس": "numtag.grammar.Grammar.counts",
    "نومتاج_جرامار_جرامار_كلوسيس": "numtag.grammar.Grammar.closes",
    "نومتاج_جرامار_جرامار_كوليكتيف_ذيل": "numtag.grammar.Grammar.collective_tail",
    "نومتاج_جرامار_جرامار_من_ذيل": "numtag.grammar.Grammar.of_tail",
    "نومتاج_جرامار_جرامار_مولتيبليرس": "numtag.grammar.Grammar.multipliers",
    "نومتاج_جرامار_جرامار_هالف_أرقام": "numtag.grammar.Grammar.half_numbers",
    "نومتاج_جرامار_جرامار_هالف_ذيل": "numtag.grammar.Grammar.half_tail",
    "نومتاج_جرامار_جرامار_هالف_كوليكتيف_ذيل": "numtag.grammar.Grammar.half_collective_tail",
    "نومتاج_جرامار_جرامار_هالف_كوليكتيفيس": "numtag.grammar.Grammar.half_collectives",
    "نومتاج_جرامار_جرامار_هوندريدس": "numtag.grammar.Grammar.hundreds",
    "نومتاج_جرامار_جرامار_وردينالس": "numtag.grammar.Grammar.ordinals",
    "نومتاج_جرامار_جرامار_ونسيجنيد_عند": "numtag.grammar.Grammar.unsigned_at",
    "نومتاج_جرامار_جمّع": "numtag.grammar.Group",
    "نومتاج_جرامار_عدد": "numtag.grammar.Count",
    "نومتاج_ديجيتس_أضف": "numtag.digits.add",
    "نومتاج_ديجيتس_جكد": "numtag.digits.gcd",
    "نومتاج_ديجيتس_ديفيد_كامل": "numtag.digits.divide_whole",
    "نومتاج_ديجيتس_راتيونال": "numtag.digits.Rational",
    "نومتاج_ديجيتس_راتيونال_سكاليد": "numtag.digits.Rational.scaled",
    "نومتاج_ديجيتس_راتيونال_فروم_ديسيمال": "numtag.digits.Rational.from_decimal",
    "نومتاج_ديجيتس_راتيونال_كانونيكال": "numtag.digits.Rational.canonical",
    "نومتاج_ديجيتس_راتيونال_هل_زيرو": "numtag.digits.Rational.is_zero",
    "نومتاج_ديجيتس_راتيونال_هل_كامل": "numtag.digits.Rational.is_whole",
    "نومتاج_ديجيتس_سوبتراكت": "numtag.digits.subtract",
    "نومتاج_ديجيتس_شيفت": "numtag.digits.shift",
    "نومتاج_ديجيتس_كومبار": "numtag.digits.compare",
    "نومتاج_ديجيتس_مولتيبلي": "numtag.digits.multiply",
    "نومتاج_ديجيتس_نورماليس": "numtag.digits.normalise",
    "نومتاج_رومان_رومان_قيمة": "numtag.roman.roman_value",
    "نومتاج_رومان_رومان_نوميرالس": "numtag.roman.roman_numerals",
    "نومتاج_فاجوي_تاج_فاجوي_كوانتيتيس": "numtag.vague.tag_vague_quantities",
    "نومتاج_ليكسيكون_تينس_وردير": "numtag.lexicon.TensOrder",
    "نومتاج_ليكسيكون_جوينير": "numtag.lexicon.Joiner",
    "نومتاج_ليكسيكون_كوي": "numtag.lexicon.Cue",
    "نومتاج_ليكسيكون_ليكسيكون": "numtag.lexicon.Lexicon",
    "نومتاج_ليكسيكون_ليكسيكون_ترتيبي_سوفيكس_فيتس": "numtag.lexicon.Lexicon.ordinal_suffix_fits",
    "نومتاج_ليكسيكون_ليكسيكون_حسب_رول": "numtag.lexicon.Lexicon.by_role",
    "نومتاج_ليكسيكون_ليكسيكون_رقم_كلمات": "numtag.lexicon.Lexicon.number_words",
    "نومتاج_ليكسيكون_ليكسيكون_فراكتيون_كلمات": "numtag.lexicon.Lexicon.fraction_words",
    "نومتاج_ليكسيكون_ليكسيكون_كاردينال_كلمات": "numtag.lexicon.Lexicon.cardinal_words",
    "نومتاج_ليكسيكون_ليكسيكون_كامل_حسب_رول": "numtag.lexicon.Lexicon.whole_by_role",
    "نومتاج_ليكسيكون_ليكسيكون_كومباوند_آخر_أجزاء": "numtag.lexicon.Lexicon.compound_last_parts",
    "نومتاج_ليكسيكون_ليكسيكون_كومباوند_أجزاء": "numtag.lexicon.Lexicon.compound_parts",
    "نومتاج_ليكسيكون_ليكسيكون_كوي": "numtag.lexicon.Lexicon.cue",
    "نومتاج_ليكسيكون_ليكسيكون_من": "numtag.lexicon.Lexicon.of",
    "نومتاج_ليكسيكون_ليكسيكون_هالف_كلمات": "numtag.lexicon.Lexicon.half_words",
    "نومتاج_ليكسيكون_ليكسيكون_وناكسينتيد_رقم_كلمات": "numtag.lexicon.Lexicon.unaccented_number_words",
    "نومتاج_ليكسيكون_وريتير_بلوك": "numtag.lexicon.writer_block",
    "نومتاج_ليكسيكون_ونسوبورتيد_لانجواج_خطأ": "numtag.lexicon.UnsupportedLanguageError",
    "نومتاج_ليكسيكون_ينتري": "numtag.lexicon.Entry",
    "نومتاج_مينتيون_جزء": "numtag.mention.Part",
    "نومتاج_مينتيون_ديجيت_شغّل": "numtag.mention.DigitRun",
    "نومتاج_مينتيون_رقم_مينتيون": "numtag.mention.NumberMention",
    "نومتاج_مينتيون_رقم_مينتيون_سبوكين": "numtag.mention.NumberMention.spoken",
    "نومتاج_مينتيون_رول": "numtag.mention.Role",
    "نومتاج_مينتيون_ريسون": "numtag.mention.Reason",
    "نومتاج_مينتيون_سكال": "numtag.mention.Scale",
    "نومتاج_مينتيون_فاجوي_كوانتيتي": "numtag.mention.VagueQuantity",
    "نومتاج_مينتيون_فاجوي_كيند": "numtag.mention.VagueKind",
    "نومتاج_مينتيون_فورم": "numtag.mention.Form",
    "نومتاج_مينتيون_كيند": "numtag.mention.Kind",
    "نومتاج_مينتيون_ميكسيد_ميسور": "numtag.mention.MixedMeasure",
    "نومتاج_مينتيون_هل_كانونيكال_قيمة": "numtag.mention.is_canonical_value",
    "نومتاج_وريتير_اس_فراكتيون": "numtag.writer.as_fraction",
    "نومتاج_وريتير_اوت_من_مدى_خطأ": "numtag.writer.OutOfRangeError",
    "نومتاج_وريتير_سبوكين_فورم": "numtag.writer.SpokenForm",
    "نومتاج_وريتير_سبيل": "numtag.writer.spell",
    "نومتاج_وريتير_سبيلينج": "numtag.writer.Spelling",
    "نومتاج_وريتير_سبيلينج_ريسون": "numtag.writer.SpellingReason",
    "نومتاج_وريتير_كابابيليتيس": "numtag.writer.capabilities",
    "نومتاج_وريتير_نو_رول": "numtag.writer.NoRule",
    "نومتاج_وريتير_نو_وريتير_خطأ": "numtag.writer.NoWriterError",
    "نومتاج_وريتير_وريتير": "numtag.writer.Writer",
    "نومتاج_وريتير_وريتير_بلورال_كاتيجوري": "numtag.writer.Writer.plural_category",
    "نومتاج_وريتير_وريتير_ريندير": "numtag.writer.Writer.render",
    "نومتاج_وريتير_وريتير_سبيك": "numtag.writer.Writer.spec",
    "نومتاج_وريتير_وريتير_فاريانتس": "numtag.writer.Writer.variants",
    "نومتاج_وريتير_وريتير_ناقص": "numtag.writer.Writer.minus",
    "نومتاج_وريتير_ونسوبورتيد_فورم_خطأ": "numtag.writer.UnsupportedFormError",
    "نومتاج_وريتير_ينفاليد_رقم_خطأ": "numtag.writer.InvalidNumberError",
}

NUMTAG_CONSTS = {
    "نومتاج_تاجير_SIGNS": "numtag.tagger.SIGNS",
    "نومتاج_تاجير_امبيجواوس_كونفيدينك": "numtag.tagger.AMBIGUOUS_CONFIDENCE",
    "نومتاج_تاجير_سوفيكس_MARK": "numtag.tagger.SUFFIX_MARK",
    "نومتاج_توكينيز_BIDI_كونترولس": "numtag.tokenize.BIDI_CONTROLS",
    "نومتاج_توكينيز_SIGNS": "numtag.tokenize.SIGNS",
    "نومتاج_توكينيز_SOFT_هيفين": "numtag.tokenize.SOFT_HYPHEN",
    "نومتاج_توكينيز_WORD_ONLY": "numtag.tokenize.WORD_ONLY",
    "نومتاج_توكينيز_سوفيكس_MARK": "numtag.tokenize.SUFFIX_MARK",
    "نومتاج_جرامار_SIGNS": "numtag.grammar.SIGNS",
    "نومتاج_جرامار_ثاوساند": "numtag.grammar.THOUSAND",
    "نومتاج_جرامار_كومباوند_دينوميناتور_WORDS": "numtag.grammar.COMPOUND_DENOMINATOR_WORDS",
    "نومتاج_فيرسيون_فيرسيون_ALPHA": "numtag.version.VERSION_ALPHA",
    "نومتاج_فيرسيون_فيرسيون_BUILD": "numtag.version.VERSION_BUILD",
    "نومتاج_فيرسيون_فيرسيون_MAJOR": "numtag.version.VERSION_MAJOR",
    "نومتاج_فيرسيون_فيرسيون_MINOR": "numtag.version.VERSION_MINOR",
    "نومتاج_فيرسيون_فيرسيون_STR": "numtag.version.VERSION_STR",
    "نومتاج_ليكسيكون_تينس_وردير_BOTH": "numtag.lexicon.TensOrder.BOTH",
    "نومتاج_ليكسيكون_تينس_وردير_TEN_UNIT": "numtag.lexicon.TensOrder.TEN_UNIT",
    "نومتاج_ليكسيكون_تينس_وردير_UNIT_TEN": "numtag.lexicon.TensOrder.UNIT_TEN",
    "نومتاج_ليكسيكون_جوينير_NEVER": "numtag.lexicon.Joiner.NEVER",
    "نومتاج_ليكسيكون_جوينير_ريكويريد": "numtag.lexicon.Joiner.REQUIRED",
    "نومتاج_ليكسيكون_جوينير_وبتيونال": "numtag.lexicon.Joiner.OPTIONAL",
    "نومتاج_ليكسيكون_سوفيكس_MARK": "numtag.lexicon.SUFFIX_MARK",
    "نومتاج_ليكسيكون_فورمات_فيرسيون": "numtag.lexicon.FORMAT_VERSION",
    "نومتاج_مينتيون_رول_BASE": "numtag.mention.Role.BASE",
    "نومتاج_مينتيون_رول_COUNT": "numtag.mention.Role.COUNT",
    "نومتاج_مينتيون_رول_HALF": "numtag.mention.Role.HALF",
    "نومتاج_مينتيون_رول_MINUS": "numtag.mention.Role.MINUS",
    "نومتاج_مينتيون_رول_OF": "numtag.mention.Role.OF",
    "نومتاج_مينتيون_رول_SCALE": "numtag.mention.Role.SCALE",
    "نومتاج_مينتيون_رول_TIMES": "numtag.mention.Role.TIMES",
    "نومتاج_مينتيون_رول_جوينير": "numtag.mention.Role.JOINER",
    "نومتاج_مينتيون_رول_ديسيمال_MARK": "numtag.mention.Role.DECIMAL_MARK",
    "نومتاج_مينتيون_رول_ديسيمالس": "numtag.mention.Role.DECIMALS",
    "نومتاج_مينتيون_رول_دينوميناتور": "numtag.mention.Role.DENOMINATOR",
    "نومتاج_مينتيون_رول_كوليكتيف": "numtag.mention.Role.COLLECTIVE",
    "نومتاج_مينتيون_رول_مانتيسا": "numtag.mention.Role.MANTISSA",
    "نومتاج_مينتيون_رول_يكسبونينت": "numtag.mention.Role.EXPONENT",
    "نومتاج_مينتيون_ريسون_ارتيكل": "numtag.mention.Reason.ARTICLE",
    "نومتاج_مينتيون_ريسون_هوموجراف": "numtag.mention.Reason.HOMOGRAPH",
    "نومتاج_مينتيون_سكال_LONG": "numtag.mention.Scale.LONG",
    "نومتاج_مينتيون_سكال_SHORT": "numtag.mention.Scale.SHORT",
    "نومتاج_مينتيون_فاجوي_كيند_اماونت": "numtag.mention.VagueKind.AMOUNT",
    "نومتاج_مينتيون_فاجوي_كيند_ماجنيتود": "numtag.mention.VagueKind.MAGNITUDE",
    "نومتاج_مينتيون_فورم_MIXED": "numtag.mention.Form.MIXED",
    "نومتاج_مينتيون_فورم_ROMAN": "numtag.mention.Form.ROMAN",
    "نومتاج_مينتيون_فورم_WORDS": "numtag.mention.Form.WORDS",
    "نومتاج_مينتيون_فورم_ديجيتس": "numtag.mention.Form.DIGITS",
    "نومتاج_مينتيون_كيند_ترتيبي": "numtag.mention.Kind.ORDINAL",
    "نومتاج_مينتيون_كيند_ديسيمال": "numtag.mention.Kind.DECIMAL",
    "نومتاج_مينتيون_كيند_فراكتيون": "numtag.mention.Kind.FRACTION",
    "نومتاج_مينتيون_كيند_كاردينال": "numtag.mention.Kind.CARDINAL",
    "نومتاج_وريتير_CALL": "numtag.writer.CALL",
    "نومتاج_وريتير_SOFT_هيفين": "numtag.writer.SOFT_HYPHEN",
    "نومتاج_وريتير_ريميندير": "numtag.writer.REMAINDER",
    "نومتاج_وريتير_سبوكين_فورم_YEAR": "numtag.writer.SpokenForm.YEAR",
    "نومتاج_وريتير_سبوكين_فورم_ترتيبي": "numtag.writer.SpokenForm.ORDINAL",
    "نومتاج_وريتير_سبوكين_فورم_ديجيتس": "numtag.writer.SpokenForm.DIGITS",
    "نومتاج_وريتير_سبوكين_فورم_كاردينال": "numtag.writer.SpokenForm.CARDINAL",
    "نومتاج_وريتير_سبيلينج_ريسون_NO_كونجونكتيون": "numtag.writer.SpellingReason.NO_CONJUNCTION",
    "نومتاج_وريتير_سبيلينج_ريسون_ستاندارد": "numtag.writer.SpellingReason.STANDARD",
    "نومتاج_وريتير_سبيلينج_ريسون_سترونج": "numtag.writer.SpellingReason.STRONG",
    "نومتاج_وريتير_سبيلينج_ريسون_فاريانت_سبيلينج": "numtag.writer.SpellingReason.VARIANT_SPELLING",
    "نومتاج_وريتير_كوتينت": "numtag.writer.QUOTIENT",
}

IMPORT_MODULES = ['numtag', 'numtag.digits', 'numtag.grammar', 'numtag.lexicon', 'numtag.mention', 'numtag.roman', 'numtag.tagger', 'numtag.tokenize', 'numtag.vague', 'numtag.version', 'numtag.writer']
IMPORT_CHECK = r"(?<![\w.])(?:numtag)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUMTAG_HELP = [
    "# numtag - مكتبة numtag للغة APL",
]

_NUMTAG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _numtag_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUMTAG_CONSTS:
        return NUMTAG_CONSTS[word]
    if word in NUMTAG_FUNCS:
        return NUMTAG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUMTAG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUMTAG_TOKEN.sub(_numtag_replace, text)
