// Card texts per language; region variants map to the nearest set, other languages fall back to English.

import { EN } from "./i18n/en";
import { NL } from "./i18n/nl";
import { DE } from "./i18n/de";
import { FR } from "./i18n/fr";
import { ES } from "./i18n/es";
import { PT } from "./i18n/pt";
import { IT } from "./i18n/it";
import { ZH_HANS } from "./i18n/zh-Hans";
import { KO } from "./i18n/ko";
import { JA } from "./i18n/ja";
import { TH } from "./i18n/th";

export const TEXTS: Record<string, Record<string, string>> = {
  en: EN,
  nl: NL,
  de: DE,
  fr: FR,
  es: ES,
  pt: PT,
  it: IT,
  "zh-Hans": ZH_HANS,
  ko: KO,
  ja: JA,
  th: TH,
};

// Every language the card has texts for, each in its own name (the editor's choices).
export const LANGUAGE_NAMES: Record<string, string> = {
  en: "English",
  nl: "Nederlands",
  de: "Deutsch",
  fr: "Français",
  es: "Español",
  pt: "Português",
  it: "Italiano",
  "zh-Hans": "简体中文",
  ko: "한국어",
  ja: "日本語",
  th: "ไทย",
};

export const LANGUAGES = Object.keys(LANGUAGE_NAMES);

/** The text set for a profile or setting language: `pt-BR` → `pt`, `zh`/`zh-Hant`/`zh-CN` → `zh-Hans`, unknown → `en`. */
export function languageKey(language?: string): string {
  const lang = (language ?? "").toLowerCase();
  const key = lang.startsWith("zh") ? "zh-Hans" : lang.slice(0, 2);
  return key in TEXTS ? key : "en";
}

export type Translate = (key: string) => string;

export function localizer(language?: string): Translate {
  const texts = TEXTS[languageKey(language)];
  return (key) => texts[key] ?? EN[key] ?? key;
}
