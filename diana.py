class Diana :
  def __init__(self, Well_id, date, oil_t):
      self.Well_id=Well_id
      self.date=date
      self.oil_t=oil_t
  def is_zero(self):
      return self.oil_t==0

  def delete_report(self,well_id,data):

      for report in self.reports:
        if report.well_id==well_id and report.date==date:
          self.reports.remove(report)
        return True
        return False
  def get_reports_by_period(self, start_date, end_date):

        result = []

        for report in self.reports:
            if start_date <= report.date <= end_date:
                result.append(report)

        result.sort(key=lambda report: report.date)

        return result

  def get_well_summary(self, well_id):

        total_oil = 0
        report_count = 0

        for report in self.reports:
            if report.well_id == well_id:
                total_oil += report.oil_t
                report_count += 1

        return total_oil, report_count
