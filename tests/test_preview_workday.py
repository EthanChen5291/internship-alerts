from tools.preview_workday import candidates


def test_only_direct_workday_links_and_one_record_per_site():
    def job(site, number):
        return {
            "organization": "Example",
            "source": "workday",
            "source_type": "ats",
            "url": f"https://example.wd5.myworkdayjobs.com/{site}/job/US/Intern_R{number}",
        }

    jobs = [job("Careers", 111), job("careers", 222), job("Early", 333)]
    jobs.append({**job("Other", 444), "source_type": "job_board"})
    assert set(candidates(jobs)) == {"workday:example:careers", "workday:example:early"}
