import unittest
from scenario_analysis import load_inputs, calculate

class ScenarioTests(unittest.TestCase):
    def test_source(self):
        rows=load_inputs()
        self.assertEqual(len(rows),5)
        self.assertEqual(rows[-1],(2031,41477.0,75507.0))
    def test_monotonicity_and_endpoints(self):
        result=calculate(load_inputs())
        self.assertEqual(len(result),25)
        for y in range(2027,2032):
            subset=[r for r in result if r['target_year']==y]
            self.assertEqual(subset[0]['scenario_mw'],subset[0]['existing_2026_adjustment_mw'])
            self.assertEqual(subset[-1]['scenario_mw'],subset[-1]['submitted_requests_mw'])
            self.assertEqual(sorted(r['scenario_mw'] for r in subset),[r['scenario_mw'] for r in subset])
        midpoint=[r for r in result if r['target_year']==2031 and r['hypothetical_increment_fraction']==0.5][0]
        self.assertEqual(midpoint['scenario_mw'],58492.0)
    def test_reject_out_of_range(self):
        with self.assertRaises(ValueError): calculate(load_inputs(),[-.1])

if __name__=='__main__': unittest.main()
