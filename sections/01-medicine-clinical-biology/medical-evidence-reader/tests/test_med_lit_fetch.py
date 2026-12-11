import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import med_lit_fetch as mlf


SAMPLE_PUBMED_XML = """
<PubmedArticleSet>
  <PubmedArticle>
    <MedlineCitation>
      <PMID>12345678</PMID>
      <Article>
        <Journal>
          <Title>NEJM Test Journal</Title>
          <JournalIssue><PubDate><Year>2025</Year></PubDate></JournalIssue>
        </Journal>
        <ArticleTitle>Randomized Trial of SGLT2 Inhibition.</ArticleTitle>
        <Abstract>
          <AbstractText Label="METHODS">Double-blind RCT.</AbstractText>
          <AbstractText Label="RESULTS">Significant reduction.</AbstractText>
        </Abstract>
        <AuthorList><Author><LastName>Smith</LastName><Initials>JA</Initials></Author></AuthorList>
      </Article>
    </MedlineCitation>
    <PubmedData>
      <ArticleIdList>
        <ArticleId IdType="doi">10.1000/test</ArticleId>
        <ArticleId IdType="pmc">PMC9999999</ArticleId>
      </ArticleIdList>
    </PubmedData>
  </PubmedArticle>
</PubmedArticleSet>
"""

SAMPLE_EPMC_XML = """
<article>
  <body>
    <sec><title>Methods</title><p>Patients were randomized 1:1.</p></sec>
    <sec><title>Results</title><p>Primary endpoint met (HR 0.74).</p></sec>
  </body>
</article>
"""


class TestMedLitFetch(unittest.TestCase):
    def test_parse_pubmed_xml(self):
        arts = mlf.parse_pubmed_xml(SAMPLE_PUBMED_XML)
        self.assertEqual(len(arts), 1)
        self.assertEqual(arts[0]["pmid"], "12345678")
        self.assertEqual(arts[0]["pmcid"], "PMC9999999")
        self.assertIn("METHODS: Double-blind RCT.", arts[0]["abstract"])

    def test_parse_epmc_fulltext(self):
        ft = mlf.parse_epmc_fulltext_sections(SAMPLE_EPMC_XML)
        self.assertEqual(ft["section_count"], 2)
        self.assertEqual(ft["sections"][0]["title"], "Methods")
        self.assertIn("HR 0.74", ft["sections"][1]["text"])


if __name__ == "__main__":
    unittest.main()
