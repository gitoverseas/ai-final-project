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
