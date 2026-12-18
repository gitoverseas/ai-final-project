# -*- coding: utf-8 -*-
"""14~15주차 수정사항 회귀 테스트: 정상, 예외, 경계, 도메인별 버그."""
from pathlib import Path
import pytest
from main import 읽기, 정제, 분류_표준화
import config


def test_정상_행은_그대로_남는다():
    남김, 버림 = 정제([{"날짜":"2026-03-02","과목":"영어","시간":"60"}], config.설정())
    assert 남김 == [("2026-03-02","영어",60)]
    assert sum(버림.values()) == 0


def test_빈칸은_버려지고_사유가_세어진다():
    남김, 버림 = 정제([{"날짜":"2026-03-02","과목":"수학","시간":" "}],config.설정())
    assert 남김 == []
    assert 버림["수치가 비어 있음"] == 1


@pytest.mark.parametrize("값,기대",[("-1",False),("0",True),("599",True),("600",True),("601",False)])
def test_경계값_600은_유효하다(값,기대):
    남김,_ = 정제([{"날짜":"2026-03-02","과목":"물리","시간":값}],config.설정())
    assert (len(남김)==1) is 기대


def test_숫자가_아니면_버린다():
    남김, 버림 = 정제([{"날짜":"2026-03-02","과목":"수학","시간":"x"}],config.설정())
    assert 남김 == [] and 버림["숫자가 아님"] == 1


def test_영문_공백_표기는_네_과목으로_통합된다():
    행들=[{"날짜":"2026-03-02","과목":이름,"시간":"10"} for 이름 in ["영 어","English","수 학","Math","물 리","Programming","프로그래밍 "]]
    남김,_=정제(행들,config.설정())
    assert set(행[1] for 행 in 남김) == {"영어","수학","물리","프로그래밍"}
    assert len([n for d,n,v in 남김 if n=="영어"]) == 2


def test_없는_파일은_오류를_숨기지_않는다(tmp_path):
    with pytest.raises(FileNotFoundError):
        읽기(tmp_path / "missing.csv")


def test_실제_자료_행수와_집계가_일치한다():
    행들=읽기(config.설정()["파일"])
    남김,버림=정제(행들,config.설정())
    assert len(행들)==102
    assert len(남김)+sum(버림.values())==102
    assert len({n for d,n,v in 남김})==4


# 추가 기능 ③/④
from main import 내보내기, main


def test_검색은_지정한_과목만_보여준다(capsys):
    main(["--subject","English"])
    out=capsys.readouterr().out
    assert "검색 과목: 영어" in out
    assert "[분류별 합계]" in out
    assert "수학" not in out


def test_내보내기_CSV의_합계는_입력과_일치한다(tmp_path):
    남김, _=정제([{"날짜":"2026-03-01","과목":"영어","시간":"20"}, {"날짜":"2026-03-02","과목":"English","시간":"30"}],config.설정())
    경로=내보내기(남김,tmp_path/"output"/"summary.csv")
    import csv
    with 경로.open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    assert rows==[{"과목":"영어","총공부시간(분)":"50","건수":"2","최댓값(분)":"30"}]
