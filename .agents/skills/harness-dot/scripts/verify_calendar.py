#!/usr/bin/env python3
"""Cross-check the stated civil-time Saju calendar inputs; not fortune accuracy."""
from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import subprocess
from zoneinfo import ZoneInfo

KST = ZoneInfo("Asia/Seoul")
CALENDAR_PROBE = r'''
import json,sys,sxtwl
from datetime import datetime,timedelta,timezone
from importlib.metadata import version
req=json.load(sys.stdin)
stems="甲乙丙丁戊己庚辛壬癸"; branches="子丑寅卯辰巳午未申酉戌亥"
def gz(value): return stems[value.tg]+branches[value.dz]
out={"engine":"sxtwl", "version":version("sxtwl"), "contexts":[]}
for context in req["contexts"]:
 dt=datetime.fromisoformat(context["civil_time"])
 day=sxtwl.fromSolar(dt.year,dt.month,dt.day)
 events={}
 for year in (dt.year-1,dt.year):
  for term in sxtwl.getJieQiByYear(year):
   if term.jqIndex%2!=1: continue  # 12 jie, not the alternating zhongqi
   v=sxtwl.JD2DD(term.jd)  # sxtwl returns UTC+08 civil calendar time
   instant=datetime(int(v.Y),int(v.M),int(v.D),tzinfo=timezone(timedelta(hours=8)))+timedelta(hours=v.h,minutes=v.m,seconds=v.s)
   events[instant.isoformat()]={"index":int(term.jqIndex),"civil_time":instant.isoformat()}
 ordered=sorted(events.values(),key=lambda e:e["civil_time"])
 before=[e for e in ordered if datetime.fromisoformat(e["civil_time"])<=dt]
 after=[e for e in ordered if datetime.fromisoformat(e["civil_time"])>dt]
 if not before or not after: raise ValueError("solar term bracket unavailable")
 out["contexts"].append({"name":context["name"],"civil_time":dt.isoformat(),
  "pillars":[gz(day.getYearGZ()),gz(day.getMonthGZ()),gz(day.getDayGZ()),gz(day.getHourGZ(dt.hour))],
  "previous_jie":before[-1],"next_jie":after[0],"on_solar_term_date":bool(day.hasJieQi())})
print(json.dumps(out,ensure_ascii=False))
'''


def verify(ephemeris: Path, calendar_python: Path, target: date) -> dict:
    from korean_lunar_calendar import KoreanLunarCalendar
    from skyfield import almanac, almanac_east_asia
    from skyfield.api import load, load_file

    contexts = [
        {"name": "birth", "civil_time": "1974-02-02T18:37:00+09:00"},
        {"name": "target", "civil_time": f"{target.isoformat()}T06:05:00+09:00"},
    ]
    p = subprocess.run([str(calendar_python), "-c", CALENDAR_PROBE],
                       input=json.dumps({"contexts": contexts}), text=True,
                       capture_output=True, timeout=30, check=True)
    baseline = json.loads(p.stdout)
    kernel_hash = hashlib.sha256(ephemeris.read_bytes()).hexdigest()
    eph = load_file(str(ephemeris))
    ts = load.timescale(builtin=True)
    records = []
    for context in baseline["contexts"]:
        civil = datetime.fromisoformat(context["civil_time"])
        korean = KoreanLunarCalendar()
        if not korean.setSolarDate(civil.year, civil.month, civil.day):
            raise ValueError("independent calendar does not support target date")
        # Korean lunar year/month names are not the Li-Chun/jie-based Saju
        # year/month convention. Only the independently computed day is used.
        import re
        independent_day = re.search(r"([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])日",
                                    korean.getChineseGapJaString()).group(1)
        events = []
        for key in ("previous_jie", "next_jie"):
            event = context[key]
            ref = datetime.fromisoformat(event["civil_time"])
            t, indices = almanac.find_discrete(
                ts.from_datetime(ref-timedelta(days=2)), ts.from_datetime(ref+timedelta(days=2)),
                almanac_east_asia.solar_terms(eph))
            expected_index = (event["index"]+18)%24
            matches = [instant for instant, index in zip(t, indices) if int(index)==expected_index]
            if len(matches)!=1:
                raise ValueError("independent solar term bracket mismatch")
            independent = matches[0].utc_datetime()
            delta = abs((independent-ref).total_seconds())
            events.append({"role": key, "name": almanac_east_asia.SOLAR_TERMS_ZHT[expected_index],
                           "sxtwl_kst": ref.astimezone(KST).isoformat(),
                           "jpl_skyfield_kst": independent.astimezone(KST).isoformat(),
                           "difference_seconds": round(delta, 6), "within_audit_tolerance": delta<=60,
                           "context_distance_seconds": round(abs((independent-civil).total_seconds()), 3)})
        terms_at_time = int(almanac_east_asia.solar_terms(eph)(ts.from_datetime(civil)))
        solar_year = civil.year-1 if civil.month<=2 and terms_at_time<21 else civil.year
        year_index = (solar_year-4)%60
        stems = "甲乙丙丁戊己庚辛壬癸"; branches = "子丑寅卯辰巳午未申酉戌亥"
        year_stem = year_index%10
        month_offset = ((terms_at_time-21)%24)//2
        month_branch = (2+month_offset)%12
        month_stem = ((year_stem%5)*2+2+month_offset)%10
        hour_branch = ((civil.hour+1)//2)%12
        hour_stem = (stems.index(independent_day[0])%5*2+hour_branch)%10
        independent_pillars = [stems[year_stem]+branches[year_index%12],
                               stems[month_stem]+branches[month_branch], independent_day,
                               stems[hour_stem]+branches[hour_branch]]
        records.append({**context, "independent_day_pillar": independent_day,
                        "independent_pillars_civil_kst": independent_pillars,
                        "four_pillar_agreement": independent_pillars==context["pillars"],
                        "day_pillar_agreement": independent_day==context["pillars"][2],
                        "solar_term_comparisons": events})
    eph.close()
    birth = datetime(1974,2,2,18,37,tzinfo=KST)
    all_agree = all(r["four_pillar_agreement"] and not r["on_solar_term_date"]
                    and all(e["within_audit_tolerance"] and e["context_distance_seconds"]>60
                            for e in r["solar_term_comparisons"]) for r in records)
    return {
        "ok": all_agree, "scope": "calendar_cross_check_only_not_predictive_validity",
        "profile": {"birthplace": "Seoul", "birth_civil_time": birth.isoformat(),
                    "utc_offset_seconds": birth.utcoffset().total_seconds(),
                    "dst_seconds": birth.dst().total_seconds(),
                    "time_policy": "civil KST; no longitude/equation-of-time correction",
                    "input_confirmation": "user confirmed Gregorian date and recorded exact birth time"},
        "engines": {"sxtwl": baseline["version"], "skyfield": version("skyfield"),
                    "korean_lunar_calendar": version("korean-lunar-calendar")},
        "ephemeris": {"name": "JPL DE440s", "file": ephemeris.name, "sha256": kernel_hash,
                      "download_source": "https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp",
                      "checksum_note": "locally recorded content hash, not a publisher checksum comparison"},
        "audit_tolerance_seconds": 60,
        "tolerance_note": "acceptance threshold for these event comparisons, not an accuracy guarantee",
        "contexts": records,
        "not_verified": ["full Saju year/month boundary rules on solar-term dates", "daewoon start convention",
                         "mean/apparent solar-time alternative", "interpretation source accuracy", "predictive accuracy"],
        "references": ["https://ssd.jpl.nasa.gov/doc/de440_de441.html",
                       "https://rhodesmill.org/skyfield/almanac.html#solar-terms",
                       "https://pypi.org/project/korean-lunar-calendar/",
                       "https://astro.kasi.re.kr/life/pageView/1"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ephemeris", required=True, type=Path)
    parser.add_argument("--calendar-python", type=Path,
                        default=Path(__file__).resolve().parents[4]/".venv/bin/python")
    parser.add_argument("--date", type=date.fromisoformat, default=datetime.now(KST).date())
    args = parser.parse_args()
    try:
        result = verify(args.ephemeris, args.calendar_python, args.date)
    except Exception as exc:
        result = {"ok": False, "error": type(exc).__name__, "scope": "calendar_cross_check"}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("ok") is True else 2


if __name__ == "__main__":
    raise SystemExit(main())
