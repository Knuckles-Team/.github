# Use-case catalogue — coverage

Every universe entry against the questions that exercise it. The committed test
(`tests/test_usecase_catalogue.py`) re-derives this matrix from `universe.json` and the
metadata blocks in `questions.md` and fails on any uncovered entry.

- Universe: **124** entries (96 connectors, 28 capabilities).
- Questions: **448**; every entry is used at least once: **100%** coverage, zero uncovered entries.
- Bands: 12 questions over 20 hops; 5 over 30 hops; flagship UC-Q9 at 38 hops (required 30-40).
- Question classes (ORG-CATALOGUE-R012): the legacy questions UC-Q1..UC-Q30 — 29 multi-connector, 1 two-connector (UC-Q8's chain carries exactly two connectors after the surgery); 27 native — 2 architecture-evolution, 2 run-traces/tool-calls, 2 prompt-optimisation, 2 evaluations, 2 decision/learning (UC-Q31..UC-Q40), plus 17 arbora out-of-the-box agent questions (UC-Q41..UC-Q57); 96 single-connector (one per connector, UC-Q58..UC-Q153); 296 two-connector (one per pair the join graph marks Connected: UC-Q154..UC-Q448 plus the legacy UC-Q8).
- Domains: all 14 catalogue domains carry at least 3 questions (the `domains` tags of the question metadata): security (26), engineering (174), finance (86), enterprise-architecture-privacy (70), earth-and-safety (23), science-research (32), home-and-family (41), making-hardware (26), land-and-cities (3), media (53), identity (35), data-platforms (151), robotics (3), quantum (3).
- Joins on main: 90 EXISTS (Connected), 5 INFERRABLE (Inferred), 22 MISSING (Not connected yet — every MISSING join has a proposed row with its delivery state in [gap-rows.md](gap-rows.md) and the ledger).
- Agents (ORG-CATALOGUE-R009.1): every agent a question names is a served prompt written `<repo>/prompts/<name>` or one of the five proposed arbora prompt rows in [gap-rows.md](gap-rows.md); the served-prompt inventory (455 entries: connector prompts, the eight main agents and the 17 arbora out-of-the-box agents) is committed in `universe.json` (`agents`).

## Matrix

Columns: the questions that use the entry (a hop on that entry).

| Entry | Kind | Domain | Questions |
|---|---|---|---|
| `medulla-asr-whisper` | capability | audio | UC-Q5, UC-Q13, UC-Q16, UC-Q27, UC-Q65, UC-Q67, UC-Q68, UC-Q94, UC-Q96, UC-Q97, UC-Q113, UC-Q121, UC-Q128 |
| `medulla-decision-eval` | capability | decisions | UC-Q37, UC-Q38, UC-Q59, UC-Q64, UC-Q69, UC-Q74, UC-Q79, UC-Q84, UC-Q89, UC-Q94, UC-Q99, UC-Q104, UC-Q109, UC-Q114, UC-Q119, UC-Q124, UC-Q129, UC-Q134, UC-Q139, UC-Q144, UC-Q149 |
| `medulla-decision-outcome-types` | capability | decisions | UC-Q1, UC-Q3, UC-Q5, UC-Q6, UC-Q9, UC-Q15, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q30, UC-Q35, UC-Q36, UC-Q37, UC-Q38, UC-Q62, UC-Q67, UC-Q72, UC-Q77, UC-Q82, UC-Q87, UC-Q92, UC-Q97, UC-Q102, UC-Q107, UC-Q112, UC-Q117, UC-Q122, UC-Q127, UC-Q132, UC-Q137, UC-Q142, UC-Q147, UC-Q152 |
| `medulla-decision-policy` | capability | decisions | UC-Q4, UC-Q5, UC-Q9, UC-Q14, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q30 |
| `medulla-decision-rank` | capability | decisions | UC-Q2, UC-Q3, UC-Q5, UC-Q6, UC-Q7, UC-Q8, UC-Q9, UC-Q10, UC-Q11, UC-Q12, UC-Q15, UC-Q16, UC-Q17, UC-Q18, UC-Q19, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q30, UC-Q32, UC-Q40, UC-Q47, UC-Q55, UC-Q56, UC-Q69, UC-Q82, UC-Q83, UC-Q100, UC-Q117, UC-Q131, UC-Q145, UC-Q162, UC-Q163, UC-Q166, UC-Q167, UC-Q171, UC-Q181, UC-Q198, UC-Q203, UC-Q204, UC-Q205, UC-Q206, UC-Q207, UC-Q210, UC-Q211, UC-Q212, UC-Q224, UC-Q225, UC-Q228, UC-Q230, UC-Q231, UC-Q236, UC-Q239, UC-Q249, UC-Q250, UC-Q251, UC-Q271, UC-Q272, UC-Q275, UC-Q277, UC-Q279, UC-Q304, UC-Q316, UC-Q318, UC-Q323, UC-Q324, UC-Q326, UC-Q329, UC-Q330, UC-Q332, UC-Q335, UC-Q337, UC-Q338, UC-Q339, UC-Q342, UC-Q344, UC-Q347, UC-Q353, UC-Q355, UC-Q357, UC-Q358, UC-Q360, UC-Q361, UC-Q366, UC-Q367, UC-Q370, UC-Q372, UC-Q377, UC-Q378, UC-Q387, UC-Q389, UC-Q395, UC-Q396, UC-Q399, UC-Q404, UC-Q414, UC-Q421, UC-Q431, UC-Q436, UC-Q440, UC-Q441, UC-Q443, UC-Q445 |
| `medulla-decision-records` | capability | decisions | UC-Q31, UC-Q32, UC-Q35, UC-Q40, UC-Q41, UC-Q42, UC-Q46, UC-Q49, UC-Q51, UC-Q52, UC-Q58, UC-Q63, UC-Q68, UC-Q73, UC-Q78, UC-Q83, UC-Q88, UC-Q93, UC-Q98, UC-Q103, UC-Q108, UC-Q113, UC-Q118, UC-Q123, UC-Q128, UC-Q133, UC-Q138, UC-Q143, UC-Q148, UC-Q153 |
| `medulla-document` | capability | documents | UC-Q2, UC-Q3, UC-Q5, UC-Q6, UC-Q8, UC-Q9, UC-Q12, UC-Q13, UC-Q15, UC-Q16, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q24, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q30, UC-Q33, UC-Q34, UC-Q43, UC-Q47, UC-Q48, UC-Q49, UC-Q50, UC-Q53, UC-Q55, UC-Q56, UC-Q57, UC-Q65, UC-Q67, UC-Q68, UC-Q76, UC-Q84, UC-Q86, UC-Q87, UC-Q93, UC-Q94, UC-Q95, UC-Q96, UC-Q97, UC-Q103, UC-Q104, UC-Q112, UC-Q113, UC-Q114, UC-Q120, UC-Q121, UC-Q126, UC-Q127, UC-Q128, UC-Q130, UC-Q132, UC-Q151, UC-Q153, UC-Q160, UC-Q164, UC-Q173, UC-Q176, UC-Q184, UC-Q187, UC-Q188, UC-Q189, UC-Q190, UC-Q191, UC-Q192, UC-Q193, UC-Q194, UC-Q195, UC-Q196, UC-Q197, UC-Q198, UC-Q199, UC-Q200, UC-Q201, UC-Q202, UC-Q203, UC-Q226, UC-Q227, UC-Q235, UC-Q240, UC-Q247, UC-Q262, UC-Q263, UC-Q280, UC-Q281, UC-Q295, UC-Q296, UC-Q297, UC-Q307, UC-Q314, UC-Q319, UC-Q320, UC-Q321, UC-Q322, UC-Q323, UC-Q331, UC-Q332, UC-Q333, UC-Q334, UC-Q335, UC-Q336, UC-Q348, UC-Q352, UC-Q363, UC-Q371, UC-Q380, UC-Q382, UC-Q388, UC-Q390, UC-Q393, UC-Q396, UC-Q397, UC-Q401, UC-Q402, UC-Q406, UC-Q415, UC-Q418, UC-Q419, UC-Q422, UC-Q426, UC-Q427, UC-Q428, UC-Q429, UC-Q430, UC-Q431, UC-Q432, UC-Q433, UC-Q434, UC-Q442, UC-Q448 |
| `medulla-federation` | capability | federation | UC-Q2, UC-Q5, UC-Q6, UC-Q9, UC-Q10, UC-Q11, UC-Q12, UC-Q13, UC-Q18, UC-Q19, UC-Q20, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q41, UC-Q50, UC-Q54, UC-Q62, UC-Q63, UC-Q64, UC-Q72, UC-Q73, UC-Q77, UC-Q79, UC-Q81, UC-Q91, UC-Q98, UC-Q99, UC-Q101, UC-Q102, UC-Q105, UC-Q106, UC-Q109, UC-Q115, UC-Q116, UC-Q118, UC-Q122, UC-Q133, UC-Q136, UC-Q137, UC-Q139, UC-Q143, UC-Q148, UC-Q150 |
| `medulla-finance` | capability | finance | UC-Q3, UC-Q9, UC-Q17, UC-Q18, UC-Q25, UC-Q69, UC-Q82, UC-Q83, UC-Q131, UC-Q145, UC-Q154, UC-Q155, UC-Q170, UC-Q179, UC-Q180, UC-Q186, UC-Q190, UC-Q208, UC-Q214, UC-Q215, UC-Q232, UC-Q234, UC-Q242, UC-Q252, UC-Q253, UC-Q268, UC-Q269, UC-Q279, UC-Q280, UC-Q281, UC-Q282, UC-Q283, UC-Q284, UC-Q285, UC-Q286, UC-Q287, UC-Q288, UC-Q289, UC-Q290, UC-Q291, UC-Q292, UC-Q293, UC-Q294, UC-Q295, UC-Q296, UC-Q297, UC-Q298, UC-Q299, UC-Q300, UC-Q301, UC-Q302, UC-Q303, UC-Q304, UC-Q305, UC-Q306, UC-Q307, UC-Q308, UC-Q309, UC-Q310, UC-Q311, UC-Q312, UC-Q313, UC-Q314, UC-Q315, UC-Q316, UC-Q317, UC-Q345, UC-Q364, UC-Q373, UC-Q381, UC-Q386, UC-Q405, UC-Q408, UC-Q410, UC-Q417, UC-Q424, UC-Q432, UC-Q434, UC-Q438 |
| `medulla-finance-market` | capability | market-data | UC-Q3, UC-Q8, UC-Q18, UC-Q25 |
| `medulla-finance-quant` | capability | quant | UC-Q18, UC-Q25 |
| `medulla-geo` | capability | geospatial | UC-Q5, UC-Q7, UC-Q9, UC-Q11, UC-Q12, UC-Q26, UC-Q59, UC-Q60, UC-Q80, UC-Q85, UC-Q88, UC-Q110, UC-Q134, UC-Q138, UC-Q142, UC-Q149, UC-Q152, UC-Q154, UC-Q155, UC-Q156, UC-Q157, UC-Q158, UC-Q159, UC-Q160, UC-Q318 |
| `medulla-h-decide-learning` | capability | decisions | UC-Q36, UC-Q39, UC-Q60, UC-Q65, UC-Q70, UC-Q75, UC-Q80, UC-Q85, UC-Q90, UC-Q95, UC-Q100, UC-Q105, UC-Q110, UC-Q115, UC-Q120, UC-Q125, UC-Q130, UC-Q135, UC-Q140, UC-Q145, UC-Q150 |
| `medulla-h-ingest` | capability | documents | UC-Q33, UC-Q34, UC-Q53, UC-Q61, UC-Q66, UC-Q71, UC-Q76, UC-Q81, UC-Q86, UC-Q91, UC-Q96, UC-Q101, UC-Q106, UC-Q111, UC-Q116, UC-Q121, UC-Q126, UC-Q131, UC-Q136, UC-Q141, UC-Q146, UC-Q151 |
| `medulla-h-ingest-repository` | capability | code-knowledge | UC-Q2, UC-Q20, UC-Q29 |
| `medulla-image` | capability | images | UC-Q5, UC-Q7, UC-Q9, UC-Q13, UC-Q14, UC-Q16, UC-Q22, UC-Q23, UC-Q27, UC-Q57, UC-Q76, UC-Q84, UC-Q178, UC-Q189, UC-Q213, UC-Q241, UC-Q252, UC-Q253, UC-Q254, UC-Q255, UC-Q256, UC-Q257, UC-Q258, UC-Q259, UC-Q260, UC-Q261, UC-Q262, UC-Q263, UC-Q264, UC-Q265, UC-Q266, UC-Q267, UC-Q268 |
| `medulla-mining` | capability | mining | UC-Q3, UC-Q5, UC-Q9, UC-Q12, UC-Q13, UC-Q18, UC-Q19, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q28, UC-Q29 |
| `medulla-prover` | capability | proof | UC-Q1, UC-Q2, UC-Q5, UC-Q6, UC-Q9, UC-Q20, UC-Q21, UC-Q22, UC-Q24, UC-Q25, UC-Q28, UC-Q29, UC-Q30, UC-Q40, UC-Q58, UC-Q119, UC-Q147 |
| `medulla-quantum-core` | capability | quantum | UC-Q9, UC-Q18, UC-Q25, UC-Q26 |
| `medulla-reasoner` | capability | reasoning | UC-Q1, UC-Q2, UC-Q3, UC-Q5, UC-Q6, UC-Q9, UC-Q11, UC-Q12, UC-Q13, UC-Q14, UC-Q15, UC-Q16, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q23, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q30, UC-Q86, UC-Q93, UC-Q103, UC-Q104, UC-Q120, UC-Q127, UC-Q132, UC-Q153 |
| `medulla-repo-index` | capability | code-knowledge | UC-Q2, UC-Q6, UC-Q20, UC-Q29, UC-Q31, UC-Q32, UC-Q44, UC-Q61, UC-Q66, UC-Q70, UC-Q71, UC-Q74, UC-Q75, UC-Q78, UC-Q89, UC-Q90, UC-Q92, UC-Q107, UC-Q108, UC-Q111, UC-Q123, UC-Q124, UC-Q125, UC-Q129, UC-Q135, UC-Q140, UC-Q141, UC-Q144, UC-Q146, UC-Q161, UC-Q162, UC-Q163, UC-Q164, UC-Q165, UC-Q166, UC-Q167, UC-Q168, UC-Q172, UC-Q174, UC-Q175, UC-Q177, UC-Q185, UC-Q187, UC-Q188, UC-Q197, UC-Q201, UC-Q202, UC-Q204, UC-Q205, UC-Q206, UC-Q207, UC-Q208, UC-Q209, UC-Q210, UC-Q211, UC-Q212, UC-Q213, UC-Q214, UC-Q215, UC-Q216, UC-Q217, UC-Q218, UC-Q219, UC-Q220, UC-Q221, UC-Q222, UC-Q223, UC-Q224, UC-Q225, UC-Q226, UC-Q227, UC-Q228, UC-Q229, UC-Q230, UC-Q231, UC-Q232, UC-Q233, UC-Q237, UC-Q238, UC-Q241, UC-Q242, UC-Q243, UC-Q244, UC-Q245, UC-Q246, UC-Q247, UC-Q248, UC-Q249, UC-Q250, UC-Q251, UC-Q260, UC-Q261, UC-Q264, UC-Q267, UC-Q270, UC-Q276, UC-Q288, UC-Q289, UC-Q294, UC-Q298, UC-Q300, UC-Q301, UC-Q303, UC-Q308, UC-Q313, UC-Q315, UC-Q320, UC-Q321, UC-Q324, UC-Q325, UC-Q326, UC-Q327, UC-Q328, UC-Q329, UC-Q330, UC-Q333, UC-Q334, UC-Q343, UC-Q354, UC-Q362, UC-Q368, UC-Q369, UC-Q374, UC-Q375, UC-Q383, UC-Q384, UC-Q385, UC-Q389, UC-Q390, UC-Q391, UC-Q392, UC-Q393, UC-Q394, UC-Q395, UC-Q400, UC-Q403, UC-Q407, UC-Q409, UC-Q412, UC-Q416, UC-Q418, UC-Q419, UC-Q420, UC-Q421, UC-Q422, UC-Q423, UC-Q424, UC-Q425, UC-Q426, UC-Q430, UC-Q433, UC-Q435, UC-Q438, UC-Q439, UC-Q443, UC-Q444, UC-Q445, UC-Q446 |
| `medulla-sdlc` | capability | sdlc | UC-Q2, UC-Q4, UC-Q5, UC-Q20, UC-Q29, UC-Q31, UC-Q32, UC-Q44, UC-Q61, UC-Q66, UC-Q70, UC-Q71, UC-Q74, UC-Q75, UC-Q78, UC-Q89, UC-Q90, UC-Q92, UC-Q107, UC-Q108, UC-Q111, UC-Q123, UC-Q124, UC-Q125, UC-Q129, UC-Q135, UC-Q140, UC-Q141, UC-Q144, UC-Q146 |
| `medulla-shacl` | capability | validation | UC-Q1, UC-Q3, UC-Q4, UC-Q5, UC-Q6, UC-Q8, UC-Q9, UC-Q10, UC-Q11, UC-Q13, UC-Q14, UC-Q15, UC-Q17, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q30, UC-Q42, UC-Q45, UC-Q46, UC-Q52, UC-Q54, UC-Q58, UC-Q62, UC-Q64, UC-Q72, UC-Q91, UC-Q100, UC-Q105, UC-Q106, UC-Q117, UC-Q118, UC-Q119, UC-Q147, UC-Q157, UC-Q168, UC-Q169, UC-Q170, UC-Q176, UC-Q177, UC-Q178, UC-Q179, UC-Q180, UC-Q181, UC-Q182, UC-Q183, UC-Q184, UC-Q185, UC-Q186, UC-Q192, UC-Q193, UC-Q194, UC-Q196, UC-Q218, UC-Q219, UC-Q221, UC-Q222, UC-Q233, UC-Q244, UC-Q245, UC-Q246, UC-Q255, UC-Q256, UC-Q258, UC-Q270, UC-Q273, UC-Q274, UC-Q278, UC-Q284, UC-Q286, UC-Q287, UC-Q291, UC-Q292, UC-Q305, UC-Q309, UC-Q310, UC-Q317, UC-Q325, UC-Q327, UC-Q328, UC-Q331, UC-Q340, UC-Q341, UC-Q346, UC-Q349, UC-Q350, UC-Q351, UC-Q356, UC-Q357, UC-Q358, UC-Q359, UC-Q360, UC-Q361, UC-Q362, UC-Q363, UC-Q364, UC-Q365, UC-Q366, UC-Q372, UC-Q373, UC-Q374, UC-Q375, UC-Q376, UC-Q377, UC-Q378, UC-Q379, UC-Q380, UC-Q381, UC-Q382, UC-Q383, UC-Q384, UC-Q385, UC-Q386, UC-Q387, UC-Q388, UC-Q398, UC-Q406, UC-Q407, UC-Q408, UC-Q409, UC-Q410, UC-Q411, UC-Q412, UC-Q413, UC-Q414, UC-Q437, UC-Q446, UC-Q447 |
| `medulla-shex` | capability | validation | UC-Q5, UC-Q9, UC-Q15, UC-Q20, UC-Q24, UC-Q29, UC-Q30 |
| `medulla-tsdb` | capability | time-series | UC-Q3, UC-Q5, UC-Q6, UC-Q9, UC-Q10, UC-Q11, UC-Q12, UC-Q13, UC-Q14, UC-Q17, UC-Q18, UC-Q19, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q29, UC-Q30, UC-Q38, UC-Q43, UC-Q45, UC-Q48, UC-Q51, UC-Q59, UC-Q60, UC-Q80, UC-Q85, UC-Q87, UC-Q88, UC-Q95, UC-Q110, UC-Q112, UC-Q114, UC-Q126, UC-Q130, UC-Q134, UC-Q138, UC-Q142, UC-Q149, UC-Q151, UC-Q152 |
| `medulla-tts-piper` | capability | audio | UC-Q5, UC-Q13 |
| `medulla-video` | capability | video | UC-Q5, UC-Q13, UC-Q22, UC-Q23, UC-Q27, UC-Q57 |
| `medulla-virtual-graph` | capability | federation | UC-Q4, UC-Q5, UC-Q9, UC-Q10, UC-Q11, UC-Q18, UC-Q19, UC-Q20, UC-Q25, UC-Q26, UC-Q29, UC-Q63, UC-Q73, UC-Q77, UC-Q79, UC-Q81, UC-Q98, UC-Q99, UC-Q101, UC-Q102, UC-Q109, UC-Q115, UC-Q116, UC-Q122, UC-Q133, UC-Q136, UC-Q137, UC-Q139, UC-Q143, UC-Q148, UC-Q150, UC-Q156, UC-Q158, UC-Q159, UC-Q161, UC-Q165, UC-Q169, UC-Q171, UC-Q172, UC-Q173, UC-Q174, UC-Q175, UC-Q182, UC-Q183, UC-Q191, UC-Q195, UC-Q199, UC-Q200, UC-Q209, UC-Q216, UC-Q217, UC-Q220, UC-Q223, UC-Q229, UC-Q234, UC-Q235, UC-Q236, UC-Q237, UC-Q238, UC-Q239, UC-Q240, UC-Q243, UC-Q248, UC-Q254, UC-Q257, UC-Q259, UC-Q265, UC-Q266, UC-Q269, UC-Q271, UC-Q272, UC-Q273, UC-Q274, UC-Q275, UC-Q276, UC-Q277, UC-Q278, UC-Q282, UC-Q283, UC-Q285, UC-Q290, UC-Q293, UC-Q299, UC-Q302, UC-Q306, UC-Q311, UC-Q312, UC-Q319, UC-Q322, UC-Q336, UC-Q337, UC-Q338, UC-Q339, UC-Q340, UC-Q341, UC-Q342, UC-Q343, UC-Q344, UC-Q345, UC-Q346, UC-Q347, UC-Q348, UC-Q349, UC-Q350, UC-Q351, UC-Q352, UC-Q353, UC-Q354, UC-Q355, UC-Q356, UC-Q359, UC-Q365, UC-Q367, UC-Q368, UC-Q369, UC-Q370, UC-Q371, UC-Q376, UC-Q379, UC-Q391, UC-Q392, UC-Q394, UC-Q397, UC-Q398, UC-Q399, UC-Q400, UC-Q401, UC-Q402, UC-Q403, UC-Q404, UC-Q405, UC-Q411, UC-Q413, UC-Q415, UC-Q416, UC-Q417, UC-Q420, UC-Q423, UC-Q425, UC-Q427, UC-Q428, UC-Q429, UC-Q435, UC-Q436, UC-Q437, UC-Q439, UC-Q440, UC-Q441, UC-Q442, UC-Q444, UC-Q447, UC-Q448 |
| `adguard-home-agent` | connector | network-security | UC-Q14, UC-Q58 |
| `agfields-mcp` | connector | agriculture | UC-Q9, UC-Q59, UC-Q154, UC-Q155, UC-Q156, UC-Q157, UC-Q158, UC-Q159, UC-Q160 |
| `air-quality-connector` | connector | air-quality | UC-Q5, UC-Q9, UC-Q60 |
| `ansible-tower-mcp` | connector | automation | UC-Q10, UC-Q29, UC-Q61, UC-Q161, UC-Q162, UC-Q163, UC-Q164, UC-Q165, UC-Q166, UC-Q167 |
| `archimate-mcp` | connector | enterprise-architecture | UC-Q4, UC-Q62, UC-Q168, UC-Q169, UC-Q170 |
| `archivebox-api` | connector | archiving | UC-Q6, UC-Q16, UC-Q27, UC-Q63, UC-Q161, UC-Q171, UC-Q172, UC-Q173, UC-Q174, UC-Q175 |
| `aris-mcp` | connector | enterprise-architecture | UC-Q4, UC-Q20, UC-Q64, UC-Q176, UC-Q177, UC-Q178, UC-Q179, UC-Q180, UC-Q181, UC-Q182, UC-Q183, UC-Q184, UC-Q185, UC-Q186 |
| `arr-mcp` | connector | media | UC-Q13, UC-Q65, UC-Q176, UC-Q187, UC-Q188, UC-Q189, UC-Q190, UC-Q191, UC-Q192, UC-Q193, UC-Q194, UC-Q195, UC-Q196, UC-Q197, UC-Q198, UC-Q199, UC-Q200, UC-Q201, UC-Q202, UC-Q203 |
| `atlassian-agent` | connector | project-management | UC-Q2, UC-Q19, UC-Q20, UC-Q66, UC-Q204, UC-Q205, UC-Q206 |
| `audio-transcriber` | connector | transcription | UC-Q13, UC-Q27, UC-Q67 |
| `audiobookshelf-mcp` | connector | audiobooks | UC-Q13, UC-Q68 |
| `bellwether-mcp` | connector | market-data | UC-Q18, UC-Q25, UC-Q69 |
| `caddy-mcp` | connector | network | UC-Q1, UC-Q14, UC-Q30, UC-Q70, UC-Q207, UC-Q208, UC-Q209, UC-Q210, UC-Q211 |
| `camunda-mcp` | connector | process | UC-Q4, UC-Q19, UC-Q71, UC-Q162, UC-Q168, UC-Q177, UC-Q187, UC-Q212, UC-Q213, UC-Q214, UC-Q215, UC-Q216, UC-Q217, UC-Q218, UC-Q219, UC-Q220, UC-Q221, UC-Q222, UC-Q223, UC-Q224, UC-Q225, UC-Q226, UC-Q227, UC-Q228, UC-Q229, UC-Q230, UC-Q231, UC-Q232 |
| `ciso-assistant-api` | connector | compliance | UC-Q1, UC-Q4, UC-Q15, UC-Q21, UC-Q30, UC-Q72, UC-Q233 |
| `clarity-api` | connector | analytics | UC-Q3, UC-Q18, UC-Q73, UC-Q234, UC-Q235, UC-Q236, UC-Q237, UC-Q238, UC-Q239, UC-Q240 |
| `cloudflare-mcp` | connector | network | UC-Q1, UC-Q14, UC-Q30, UC-Q74, UC-Q207 |
| `container-manager-mcp` | connector | deployment | UC-Q1, UC-Q21, UC-Q29, UC-Q75, UC-Q163, UC-Q188, UC-Q212, UC-Q241, UC-Q242, UC-Q243, UC-Q244, UC-Q245, UC-Q246, UC-Q247, UC-Q248, UC-Q249, UC-Q250, UC-Q251 |
| `craft-suite-api` | connector | making | UC-Q8, UC-Q9, UC-Q22, UC-Q24, UC-Q28, UC-Q76, UC-Q178, UC-Q189, UC-Q213, UC-Q241, UC-Q252, UC-Q253, UC-Q254, UC-Q255, UC-Q256, UC-Q257, UC-Q258, UC-Q259, UC-Q260, UC-Q261, UC-Q262, UC-Q263, UC-Q264, UC-Q265, UC-Q266, UC-Q267, UC-Q268 |
| `data-science-mcp` | connector | data-science | UC-Q3, UC-Q6, UC-Q10, UC-Q19, UC-Q29, UC-Q77, UC-Q169, UC-Q269 |
| `dockerhub-api` | connector | code-delivery | UC-Q1, UC-Q20, UC-Q21, UC-Q30, UC-Q78, UC-Q270 |
| `documentdb-mcp` | connector | data-platform | UC-Q2, UC-Q10, UC-Q29, UC-Q79, UC-Q271, UC-Q272, UC-Q273, UC-Q274, UC-Q275, UC-Q276, UC-Q277, UC-Q278 |
| `earth-observation-mcp` | connector | earth-observation | UC-Q5, UC-Q9, UC-Q12, UC-Q80 |
| `egeria-mcp` | connector | metadata | UC-Q4, UC-Q20, UC-Q81 |
| `emerald-exchange` | connector | markets | UC-Q3, UC-Q8, UC-Q9, UC-Q18, UC-Q25, UC-Q28, UC-Q30, UC-Q82, UC-Q154, UC-Q170, UC-Q179, UC-Q190, UC-Q208, UC-Q214, UC-Q234, UC-Q242, UC-Q252, UC-Q269, UC-Q279, UC-Q280, UC-Q281, UC-Q282, UC-Q283, UC-Q284, UC-Q285, UC-Q286, UC-Q287, UC-Q288, UC-Q289, UC-Q290, UC-Q291, UC-Q292, UC-Q293, UC-Q294, UC-Q295, UC-Q296, UC-Q297, UC-Q298, UC-Q299, UC-Q300, UC-Q301, UC-Q302, UC-Q303, UC-Q304, UC-Q305, UC-Q306, UC-Q307 |
| `erpnext-agent` | connector | erp | UC-Q3, UC-Q9, UC-Q18, UC-Q19, UC-Q25, UC-Q28, UC-Q83, UC-Q155, UC-Q180, UC-Q215, UC-Q253, UC-Q279, UC-Q308, UC-Q309, UC-Q310, UC-Q311, UC-Q312, UC-Q313, UC-Q314, UC-Q315, UC-Q316, UC-Q317 |
| `fan-manager` | connector | hardware | UC-Q14, UC-Q84 |
| `flight-sources-mcp` | connector | aviation | UC-Q5, UC-Q7, UC-Q9, UC-Q11, UC-Q12, UC-Q26, UC-Q85, UC-Q318 |
| `freshrss-agent` | connector | news | UC-Q6, UC-Q16, UC-Q86 |
| `frigate-mcp` | connector | home-security | UC-Q14, UC-Q22, UC-Q23, UC-Q24, UC-Q30, UC-Q87, UC-Q235, UC-Q280, UC-Q319, UC-Q320, UC-Q321, UC-Q322, UC-Q323 |
| `geo-news-mcp` | connector | geopolitics | UC-Q5, UC-Q9, UC-Q11, UC-Q26, UC-Q88 |
| `github-agent` | connector | code-delivery | UC-Q1, UC-Q2, UC-Q20, UC-Q21, UC-Q29, UC-Q30, UC-Q89, UC-Q204, UC-Q324, UC-Q325, UC-Q326 |
| `gitlab-api` | connector | code-delivery | UC-Q2, UC-Q6, UC-Q20, UC-Q90, UC-Q205, UC-Q308, UC-Q324, UC-Q327, UC-Q328, UC-Q329 |
| `global-law-connector` | connector | legal | UC-Q15, UC-Q91 |
| `grafana-mcp` | connector | observability | UC-Q10, UC-Q14, UC-Q19, UC-Q20, UC-Q23, UC-Q29, UC-Q92, UC-Q330 |
| `gramps-mcp` | connector | genealogy | UC-Q7, UC-Q16, UC-Q27, UC-Q93, UC-Q331 |
| `hdhomerun-mcp` | connector | television | UC-Q13, UC-Q27, UC-Q94, UC-Q332 |
| `home-assistant-agent` | connector | home | UC-Q5, UC-Q7, UC-Q14, UC-Q17, UC-Q22, UC-Q23, UC-Q24, UC-Q95, UC-Q164 |
| `immich-api` | connector | photos | UC-Q7, UC-Q13, UC-Q16, UC-Q27, UC-Q96 |
| `jellyfin-mcp` | connector | media | UC-Q7, UC-Q13, UC-Q27, UC-Q97, UC-Q281, UC-Q333, UC-Q334, UC-Q335, UC-Q336 |
| `jena-mcp` | connector | retrieval | UC-Q6, UC-Q98, UC-Q156, UC-Q209, UC-Q216, UC-Q254, UC-Q271, UC-Q282, UC-Q337, UC-Q338, UC-Q339, UC-Q340, UC-Q341, UC-Q342, UC-Q343, UC-Q344, UC-Q345, UC-Q346, UC-Q347, UC-Q348 |
| `kafka-mcp` | connector | data-platform | UC-Q2, UC-Q10, UC-Q19, UC-Q29, UC-Q99, UC-Q191, UC-Q217, UC-Q243, UC-Q272, UC-Q283, UC-Q337, UC-Q349, UC-Q350, UC-Q351, UC-Q352, UC-Q353, UC-Q354, UC-Q355, UC-Q356 |
| `keycloak-agent` | connector | identity | UC-Q1, UC-Q21, UC-Q30, UC-Q100, UC-Q192, UC-Q218, UC-Q255, UC-Q284, UC-Q309, UC-Q327, UC-Q331, UC-Q357, UC-Q358, UC-Q359, UC-Q360, UC-Q361, UC-Q362, UC-Q363, UC-Q364, UC-Q365, UC-Q366 |
| `lakekeeper-mcp` | connector | data-platform | UC-Q10, UC-Q29, UC-Q101, UC-Q338, UC-Q367 |
| `langfuse-agent` | connector | agent-operations | UC-Q2, UC-Q19, UC-Q20, UC-Q29, UC-Q102, UC-Q236, UC-Q285, UC-Q319, UC-Q368, UC-Q369, UC-Q370, UC-Q371 |
| `launches-mcp` | connector | space | UC-Q12, UC-Q103 |
| `lean-mcp` | connector | proof | UC-Q6, UC-Q20, UC-Q104 |
| `leanix-agent` | connector | enterprise-architecture | UC-Q4, UC-Q20, UC-Q105, UC-Q193, UC-Q244, UC-Q286, UC-Q357, UC-Q372, UC-Q373, UC-Q374, UC-Q375 |
| `legal-peripherals-mcp` | connector | legal | UC-Q15, UC-Q21, UC-Q30, UC-Q106, UC-Q157, UC-Q181, UC-Q194, UC-Q219, UC-Q245, UC-Q256, UC-Q287, UC-Q310, UC-Q349, UC-Q358, UC-Q376, UC-Q377, UC-Q378, UC-Q379, UC-Q380, UC-Q381, UC-Q382, UC-Q383, UC-Q384, UC-Q385, UC-Q386, UC-Q387, UC-Q388 |
| `lgtm-mcp` | connector | code-delivery | UC-Q1, UC-Q2, UC-Q20, UC-Q30, UC-Q107, UC-Q237, UC-Q288, UC-Q320, UC-Q333, UC-Q368, UC-Q389, UC-Q390, UC-Q391, UC-Q392, UC-Q393 |
| `listmonk-api` | connector | communication | UC-Q7, UC-Q9, UC-Q17, UC-Q30, UC-Q108 |
| `lucerna-mcp` | connector | search | UC-Q16, UC-Q109, UC-Q171 |
| `maritime-ais-mcp` | connector | maritime | UC-Q11, UC-Q26, UC-Q110, UC-Q318 |
| `mattermost-mcp` | connector | communication | UC-Q1, UC-Q2, UC-Q5, UC-Q11, UC-Q19, UC-Q20, UC-Q21, UC-Q23, UC-Q29, UC-Q30, UC-Q111, UC-Q289, UC-Q394, UC-Q395 |
| `mealie-mcp` | connector | nutrition | UC-Q7, UC-Q17, UC-Q112, UC-Q396 |
| `media-downloader` | connector | media-acquisition | UC-Q13, UC-Q27, UC-Q113, UC-Q332 |
| `microsoft-agent` | connector | productivity | UC-Q3, UC-Q4, UC-Q7, UC-Q15, UC-Q17, UC-Q21, UC-Q30, UC-Q114, UC-Q397 |
| `nextcloud-agent` | connector | files | UC-Q3, UC-Q7, UC-Q9, UC-Q13, UC-Q15, UC-Q17, UC-Q21, UC-Q28, UC-Q115, UC-Q182, UC-Q195, UC-Q220, UC-Q257, UC-Q290, UC-Q311, UC-Q339, UC-Q359, UC-Q376, UC-Q394, UC-Q397, UC-Q398, UC-Q399, UC-Q400, UC-Q401, UC-Q402, UC-Q403, UC-Q404, UC-Q405 |
| `objectstore-mcp` | connector | data-platform | UC-Q10, UC-Q29, UC-Q116 |
| `okta-agent` | connector | identity | UC-Q1, UC-Q4, UC-Q21, UC-Q30, UC-Q117, UC-Q196, UC-Q221, UC-Q246, UC-Q273, UC-Q291, UC-Q328, UC-Q350, UC-Q360, UC-Q377, UC-Q406, UC-Q407 |
| `onetrust-api` | connector | privacy | UC-Q1, UC-Q4, UC-Q15, UC-Q21, UC-Q30, UC-Q118, UC-Q222, UC-Q258, UC-Q292, UC-Q340, UC-Q361, UC-Q372, UC-Q378, UC-Q398, UC-Q408, UC-Q409, UC-Q410 |
| `openbao-mcp` | connector | secrets | UC-Q1, UC-Q21, UC-Q30, UC-Q119, UC-Q274, UC-Q325, UC-Q341, UC-Q351, UC-Q411, UC-Q412, UC-Q413, UC-Q414 |
| `orbital-catalog-mcp` | connector | space | UC-Q5, UC-Q9, UC-Q12, UC-Q120 |
| `owncast-agent` | connector | streaming | UC-Q13, UC-Q121 |
| `paperless-ngx-mcp` | connector | documents | UC-Q3, UC-Q9, UC-Q15, UC-Q18, UC-Q24, UC-Q27, UC-Q28, UC-Q122, UC-Q158, UC-Q183, UC-Q223, UC-Q259, UC-Q293, UC-Q312, UC-Q379, UC-Q399, UC-Q415, UC-Q416, UC-Q417 |
| `plane-agent` | connector | project-management | UC-Q2, UC-Q3, UC-Q4, UC-Q5, UC-Q6, UC-Q9, UC-Q19, UC-Q20, UC-Q29, UC-Q123, UC-Q206, UC-Q326, UC-Q329, UC-Q418 |
| `portainer-agent` | connector | deployment | UC-Q1, UC-Q10, UC-Q21, UC-Q29, UC-Q124, UC-Q172, UC-Q197, UC-Q224, UC-Q260, UC-Q362, UC-Q400, UC-Q419, UC-Q420, UC-Q421 |
| `postiz-agent` | connector | communication | UC-Q9, UC-Q17, UC-Q30, UC-Q125, UC-Q225, UC-Q238, UC-Q261, UC-Q294, UC-Q313, UC-Q321, UC-Q334, UC-Q369, UC-Q389, UC-Q422, UC-Q423, UC-Q424, UC-Q425, UC-Q426 |
| `public-cameras-mcp` | connector | cameras | UC-Q5, UC-Q9, UC-Q11, UC-Q26, UC-Q126 |
| `pulselink-mcp` | connector | research | UC-Q16, UC-Q127, UC-Q295, UC-Q335, UC-Q390, UC-Q422, UC-Q427 |
| `qbittorrent-agent` | connector | media-acquisition | UC-Q13, UC-Q128, UC-Q173, UC-Q198, UC-Q226, UC-Q247, UC-Q262, UC-Q296, UC-Q352, UC-Q363, UC-Q380, UC-Q401, UC-Q406, UC-Q418, UC-Q419, UC-Q428, UC-Q429, UC-Q430, UC-Q431 |
| `repository-manager` | connector | code-delivery | UC-Q6, UC-Q20, UC-Q129 |
| `rom-manager` | connector | retro-gaming | UC-Q13, UC-Q130 |
| `salesforce-agent` | connector | crm | UC-Q2, UC-Q3, UC-Q4, UC-Q9, UC-Q18, UC-Q20, UC-Q25, UC-Q28, UC-Q30, UC-Q131, UC-Q364, UC-Q373, UC-Q381, UC-Q408, UC-Q432 |
| `scholarx` | connector | research | UC-Q6, UC-Q12, UC-Q16, UC-Q22, UC-Q24, UC-Q132, UC-Q184, UC-Q227, UC-Q263, UC-Q297, UC-Q314, UC-Q382, UC-Q402, UC-Q415, UC-Q433, UC-Q434 |
| `searxng-mcp` | connector | search | UC-Q6, UC-Q16, UC-Q133, UC-Q275, UC-Q342, UC-Q353, UC-Q411, UC-Q435, UC-Q436, UC-Q437 |
| `seismic-events-mcp` | connector | seismic | UC-Q5, UC-Q9, UC-Q134 |
| `servicenow-api` | connector | service-management | UC-Q1, UC-Q2, UC-Q4, UC-Q19, UC-Q20, UC-Q21, UC-Q29, UC-Q30, UC-Q135, UC-Q185, UC-Q228, UC-Q233, UC-Q264, UC-Q298, UC-Q315, UC-Q330, UC-Q383, UC-Q395, UC-Q403, UC-Q416, UC-Q433, UC-Q438 |
| `spark-mcp` | connector | data-platform | UC-Q10, UC-Q29, UC-Q136, UC-Q165, UC-Q199, UC-Q229, UC-Q248, UC-Q265, UC-Q365, UC-Q404, UC-Q420, UC-Q428, UC-Q439 |
| `sql-mcp` | connector | data-platform | UC-Q2, UC-Q4, UC-Q10, UC-Q19, UC-Q29, UC-Q137, UC-Q440 |
| `static-infra-content` | connector | infrastructure-reference | UC-Q11, UC-Q138 |
| `stirlingpdf-agent` | connector | documents | UC-Q3, UC-Q9, UC-Q15, UC-Q24, UC-Q28, UC-Q139, UC-Q200, UC-Q266, UC-Q299, UC-Q429, UC-Q441, UC-Q442 |
| `systems-manager` | connector | systems | UC-Q5, UC-Q14, UC-Q23, UC-Q140, UC-Q166, UC-Q174, UC-Q201, UC-Q249, UC-Q267, UC-Q300, UC-Q374, UC-Q443 |
| `technitium-dns-mcp` | connector | network | UC-Q1, UC-Q14, UC-Q30, UC-Q141, UC-Q175, UC-Q202, UC-Q210, UC-Q230, UC-Q250, UC-Q276, UC-Q301, UC-Q343, UC-Q354, UC-Q375, UC-Q384, UC-Q407, UC-Q412, UC-Q421, UC-Q430, UC-Q435, UC-Q443, UC-Q444, UC-Q445, UC-Q446 |
| `transit-mobility-mcp` | connector | mobility | UC-Q5, UC-Q7, UC-Q9, UC-Q11, UC-Q17, UC-Q26, UC-Q142 |
| `trino-connector` | connector | federation | UC-Q10, UC-Q29, UC-Q143, UC-Q277, UC-Q302, UC-Q336, UC-Q344, UC-Q355, UC-Q367, UC-Q391, UC-Q413, UC-Q423, UC-Q427, UC-Q436, UC-Q441, UC-Q444, UC-Q447 |
| `tunnel-manager` | connector | remote-access | UC-Q10, UC-Q14, UC-Q21, UC-Q23, UC-Q29, UC-Q30, UC-Q144, UC-Q167, UC-Q211, UC-Q231, UC-Q251, UC-Q303, UC-Q385, UC-Q409, UC-Q439, UC-Q445 |
| `twenty-mcp` | connector | crm | UC-Q2, UC-Q3, UC-Q9, UC-Q18, UC-Q30, UC-Q145, UC-Q186, UC-Q232, UC-Q268, UC-Q304, UC-Q316, UC-Q345, UC-Q386, UC-Q405, UC-Q410, UC-Q417, UC-Q424, UC-Q434, UC-Q438 |
| `uptime-kuma-agent` | connector | observability | UC-Q1, UC-Q2, UC-Q10, UC-Q14, UC-Q19, UC-Q20, UC-Q23, UC-Q29, UC-Q146 |
| `vaultwarden-mcp` | connector | secrets | UC-Q1, UC-Q21, UC-Q30, UC-Q147, UC-Q270, UC-Q278, UC-Q305, UC-Q317, UC-Q346, UC-Q356, UC-Q366, UC-Q387, UC-Q414, UC-Q437, UC-Q446, UC-Q447 |
| `vector-mcp` | connector | retrieval | UC-Q6, UC-Q148, UC-Q440 |
| `weather-observations-mcp` | connector | weather | UC-Q5, UC-Q7, UC-Q9, UC-Q11, UC-Q17, UC-Q26, UC-Q149 |
| `webarchiver` | connector | archiving | UC-Q6, UC-Q16, UC-Q27, UC-Q150, UC-Q159, UC-Q239, UC-Q306, UC-Q322, UC-Q347, UC-Q370, UC-Q392, UC-Q425, UC-Q448 |
| `wger-agent` | connector | fitness | UC-Q7, UC-Q17, UC-Q151, UC-Q160, UC-Q203, UC-Q240, UC-Q307, UC-Q323, UC-Q348, UC-Q371, UC-Q388, UC-Q393, UC-Q396, UC-Q426, UC-Q431, UC-Q432, UC-Q442, UC-Q448 |
| `wildfire-firms-mcp` | connector | wildfire | UC-Q5, UC-Q9, UC-Q152 |
| `world-reference-mcp` | connector | reference-data | UC-Q6, UC-Q16, UC-Q22, UC-Q24, UC-Q153 |

## Per-entry question list

- `medulla-asr-whisper` (capability, audio): UC-Q5, UC-Q13, UC-Q16, UC-Q27, UC-Q65, UC-Q67, UC-Q68, UC-Q94, UC-Q96, UC-Q97, UC-Q113, UC-Q121, UC-Q128
- `medulla-decision-eval` (capability, decisions): UC-Q37, UC-Q38, UC-Q59, UC-Q64, UC-Q69, UC-Q74, UC-Q79, UC-Q84, UC-Q89, UC-Q94, UC-Q99, UC-Q104, UC-Q109, UC-Q114, UC-Q119, UC-Q124, UC-Q129, UC-Q134, UC-Q139, UC-Q144, UC-Q149
- `medulla-decision-outcome-types` (capability, decisions): UC-Q1, UC-Q3, UC-Q5, UC-Q6, UC-Q9, UC-Q15, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q30, UC-Q35, UC-Q36, UC-Q37, UC-Q38, UC-Q62, UC-Q67, UC-Q72, UC-Q77, UC-Q82, UC-Q87, UC-Q92, UC-Q97, UC-Q102, UC-Q107, UC-Q112, UC-Q117, UC-Q122, UC-Q127, UC-Q132, UC-Q137, UC-Q142, UC-Q147, UC-Q152
- `medulla-decision-policy` (capability, decisions): UC-Q4, UC-Q5, UC-Q9, UC-Q14, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q30
- `medulla-decision-rank` (capability, decisions): UC-Q2, UC-Q3, UC-Q5, UC-Q6, UC-Q7, UC-Q8, UC-Q9, UC-Q10, UC-Q11, UC-Q12, UC-Q15, UC-Q16, UC-Q17, UC-Q18, UC-Q19, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q30, UC-Q32, UC-Q40, UC-Q47, UC-Q55, UC-Q56, UC-Q69, UC-Q82, UC-Q83, UC-Q100, UC-Q117, UC-Q131, UC-Q145, UC-Q162, UC-Q163, UC-Q166, UC-Q167, UC-Q171, UC-Q181, UC-Q198, UC-Q203, UC-Q204, UC-Q205, UC-Q206, UC-Q207, UC-Q210, UC-Q211, UC-Q212, UC-Q224, UC-Q225, UC-Q228, UC-Q230, UC-Q231, UC-Q236, UC-Q239, UC-Q249, UC-Q250, UC-Q251, UC-Q271, UC-Q272, UC-Q275, UC-Q277, UC-Q279, UC-Q304, UC-Q316, UC-Q318, UC-Q323, UC-Q324, UC-Q326, UC-Q329, UC-Q330, UC-Q332, UC-Q335, UC-Q337, UC-Q338, UC-Q339, UC-Q342, UC-Q344, UC-Q347, UC-Q353, UC-Q355, UC-Q357, UC-Q358, UC-Q360, UC-Q361, UC-Q366, UC-Q367, UC-Q370, UC-Q372, UC-Q377, UC-Q378, UC-Q387, UC-Q389, UC-Q395, UC-Q396, UC-Q399, UC-Q404, UC-Q414, UC-Q421, UC-Q431, UC-Q436, UC-Q440, UC-Q441, UC-Q443, UC-Q445
- `medulla-decision-records` (capability, decisions): UC-Q31, UC-Q32, UC-Q35, UC-Q40, UC-Q41, UC-Q42, UC-Q46, UC-Q49, UC-Q51, UC-Q52, UC-Q58, UC-Q63, UC-Q68, UC-Q73, UC-Q78, UC-Q83, UC-Q88, UC-Q93, UC-Q98, UC-Q103, UC-Q108, UC-Q113, UC-Q118, UC-Q123, UC-Q128, UC-Q133, UC-Q138, UC-Q143, UC-Q148, UC-Q153
- `medulla-document` (capability, documents): UC-Q2, UC-Q3, UC-Q5, UC-Q6, UC-Q8, UC-Q9, UC-Q12, UC-Q13, UC-Q15, UC-Q16, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q24, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q30, UC-Q33, UC-Q34, UC-Q43, UC-Q47, UC-Q48, UC-Q49, UC-Q50, UC-Q53, UC-Q55, UC-Q56, UC-Q57, UC-Q65, UC-Q67, UC-Q68, UC-Q76, UC-Q84, UC-Q86, UC-Q87, UC-Q93, UC-Q94, UC-Q95, UC-Q96, UC-Q97, UC-Q103, UC-Q104, UC-Q112, UC-Q113, UC-Q114, UC-Q120, UC-Q121, UC-Q126, UC-Q127, UC-Q128, UC-Q130, UC-Q132, UC-Q151, UC-Q153, UC-Q160, UC-Q164, UC-Q173, UC-Q176, UC-Q184, UC-Q187, UC-Q188, UC-Q189, UC-Q190, UC-Q191, UC-Q192, UC-Q193, UC-Q194, UC-Q195, UC-Q196, UC-Q197, UC-Q198, UC-Q199, UC-Q200, UC-Q201, UC-Q202, UC-Q203, UC-Q226, UC-Q227, UC-Q235, UC-Q240, UC-Q247, UC-Q262, UC-Q263, UC-Q280, UC-Q281, UC-Q295, UC-Q296, UC-Q297, UC-Q307, UC-Q314, UC-Q319, UC-Q320, UC-Q321, UC-Q322, UC-Q323, UC-Q331, UC-Q332, UC-Q333, UC-Q334, UC-Q335, UC-Q336, UC-Q348, UC-Q352, UC-Q363, UC-Q371, UC-Q380, UC-Q382, UC-Q388, UC-Q390, UC-Q393, UC-Q396, UC-Q397, UC-Q401, UC-Q402, UC-Q406, UC-Q415, UC-Q418, UC-Q419, UC-Q422, UC-Q426, UC-Q427, UC-Q428, UC-Q429, UC-Q430, UC-Q431, UC-Q432, UC-Q433, UC-Q434, UC-Q442, UC-Q448
- `medulla-federation` (capability, federation): UC-Q2, UC-Q5, UC-Q6, UC-Q9, UC-Q10, UC-Q11, UC-Q12, UC-Q13, UC-Q18, UC-Q19, UC-Q20, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q41, UC-Q50, UC-Q54, UC-Q62, UC-Q63, UC-Q64, UC-Q72, UC-Q73, UC-Q77, UC-Q79, UC-Q81, UC-Q91, UC-Q98, UC-Q99, UC-Q101, UC-Q102, UC-Q105, UC-Q106, UC-Q109, UC-Q115, UC-Q116, UC-Q118, UC-Q122, UC-Q133, UC-Q136, UC-Q137, UC-Q139, UC-Q143, UC-Q148, UC-Q150
- `medulla-finance` (capability, finance): UC-Q3, UC-Q9, UC-Q17, UC-Q18, UC-Q25, UC-Q69, UC-Q82, UC-Q83, UC-Q131, UC-Q145, UC-Q154, UC-Q155, UC-Q170, UC-Q179, UC-Q180, UC-Q186, UC-Q190, UC-Q208, UC-Q214, UC-Q215, UC-Q232, UC-Q234, UC-Q242, UC-Q252, UC-Q253, UC-Q268, UC-Q269, UC-Q279, UC-Q280, UC-Q281, UC-Q282, UC-Q283, UC-Q284, UC-Q285, UC-Q286, UC-Q287, UC-Q288, UC-Q289, UC-Q290, UC-Q291, UC-Q292, UC-Q293, UC-Q294, UC-Q295, UC-Q296, UC-Q297, UC-Q298, UC-Q299, UC-Q300, UC-Q301, UC-Q302, UC-Q303, UC-Q304, UC-Q305, UC-Q306, UC-Q307, UC-Q308, UC-Q309, UC-Q310, UC-Q311, UC-Q312, UC-Q313, UC-Q314, UC-Q315, UC-Q316, UC-Q317, UC-Q345, UC-Q364, UC-Q373, UC-Q381, UC-Q386, UC-Q405, UC-Q408, UC-Q410, UC-Q417, UC-Q424, UC-Q432, UC-Q434, UC-Q438
- `medulla-finance-market` (capability, market-data): UC-Q3, UC-Q8, UC-Q18, UC-Q25
- `medulla-finance-quant` (capability, quant): UC-Q18, UC-Q25
- `medulla-geo` (capability, geospatial): UC-Q5, UC-Q7, UC-Q9, UC-Q11, UC-Q12, UC-Q26, UC-Q59, UC-Q60, UC-Q80, UC-Q85, UC-Q88, UC-Q110, UC-Q134, UC-Q138, UC-Q142, UC-Q149, UC-Q152, UC-Q154, UC-Q155, UC-Q156, UC-Q157, UC-Q158, UC-Q159, UC-Q160, UC-Q318
- `medulla-h-decide-learning` (capability, decisions): UC-Q36, UC-Q39, UC-Q60, UC-Q65, UC-Q70, UC-Q75, UC-Q80, UC-Q85, UC-Q90, UC-Q95, UC-Q100, UC-Q105, UC-Q110, UC-Q115, UC-Q120, UC-Q125, UC-Q130, UC-Q135, UC-Q140, UC-Q145, UC-Q150
- `medulla-h-ingest` (capability, documents): UC-Q33, UC-Q34, UC-Q53, UC-Q61, UC-Q66, UC-Q71, UC-Q76, UC-Q81, UC-Q86, UC-Q91, UC-Q96, UC-Q101, UC-Q106, UC-Q111, UC-Q116, UC-Q121, UC-Q126, UC-Q131, UC-Q136, UC-Q141, UC-Q146, UC-Q151
- `medulla-h-ingest-repository` (capability, code-knowledge): UC-Q2, UC-Q20, UC-Q29
- `medulla-image` (capability, images): UC-Q5, UC-Q7, UC-Q9, UC-Q13, UC-Q14, UC-Q16, UC-Q22, UC-Q23, UC-Q27, UC-Q57, UC-Q76, UC-Q84, UC-Q178, UC-Q189, UC-Q213, UC-Q241, UC-Q252, UC-Q253, UC-Q254, UC-Q255, UC-Q256, UC-Q257, UC-Q258, UC-Q259, UC-Q260, UC-Q261, UC-Q262, UC-Q263, UC-Q264, UC-Q265, UC-Q266, UC-Q267, UC-Q268
- `medulla-mining` (capability, mining): UC-Q3, UC-Q5, UC-Q9, UC-Q12, UC-Q13, UC-Q18, UC-Q19, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q28, UC-Q29
- `medulla-prover` (capability, proof): UC-Q1, UC-Q2, UC-Q5, UC-Q6, UC-Q9, UC-Q20, UC-Q21, UC-Q22, UC-Q24, UC-Q25, UC-Q28, UC-Q29, UC-Q30, UC-Q40, UC-Q58, UC-Q119, UC-Q147
- `medulla-quantum-core` (capability, quantum): UC-Q9, UC-Q18, UC-Q25, UC-Q26
- `medulla-reasoner` (capability, reasoning): UC-Q1, UC-Q2, UC-Q3, UC-Q5, UC-Q6, UC-Q9, UC-Q11, UC-Q12, UC-Q13, UC-Q14, UC-Q15, UC-Q16, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q23, UC-Q25, UC-Q26, UC-Q28, UC-Q29, UC-Q30, UC-Q86, UC-Q93, UC-Q103, UC-Q104, UC-Q120, UC-Q127, UC-Q132, UC-Q153
- `medulla-repo-index` (capability, code-knowledge): UC-Q2, UC-Q6, UC-Q20, UC-Q29, UC-Q31, UC-Q32, UC-Q44, UC-Q61, UC-Q66, UC-Q70, UC-Q71, UC-Q74, UC-Q75, UC-Q78, UC-Q89, UC-Q90, UC-Q92, UC-Q107, UC-Q108, UC-Q111, UC-Q123, UC-Q124, UC-Q125, UC-Q129, UC-Q135, UC-Q140, UC-Q141, UC-Q144, UC-Q146, UC-Q161, UC-Q162, UC-Q163, UC-Q164, UC-Q165, UC-Q166, UC-Q167, UC-Q168, UC-Q172, UC-Q174, UC-Q175, UC-Q177, UC-Q185, UC-Q187, UC-Q188, UC-Q197, UC-Q201, UC-Q202, UC-Q204, UC-Q205, UC-Q206, UC-Q207, UC-Q208, UC-Q209, UC-Q210, UC-Q211, UC-Q212, UC-Q213, UC-Q214, UC-Q215, UC-Q216, UC-Q217, UC-Q218, UC-Q219, UC-Q220, UC-Q221, UC-Q222, UC-Q223, UC-Q224, UC-Q225, UC-Q226, UC-Q227, UC-Q228, UC-Q229, UC-Q230, UC-Q231, UC-Q232, UC-Q233, UC-Q237, UC-Q238, UC-Q241, UC-Q242, UC-Q243, UC-Q244, UC-Q245, UC-Q246, UC-Q247, UC-Q248, UC-Q249, UC-Q250, UC-Q251, UC-Q260, UC-Q261, UC-Q264, UC-Q267, UC-Q270, UC-Q276, UC-Q288, UC-Q289, UC-Q294, UC-Q298, UC-Q300, UC-Q301, UC-Q303, UC-Q308, UC-Q313, UC-Q315, UC-Q320, UC-Q321, UC-Q324, UC-Q325, UC-Q326, UC-Q327, UC-Q328, UC-Q329, UC-Q330, UC-Q333, UC-Q334, UC-Q343, UC-Q354, UC-Q362, UC-Q368, UC-Q369, UC-Q374, UC-Q375, UC-Q383, UC-Q384, UC-Q385, UC-Q389, UC-Q390, UC-Q391, UC-Q392, UC-Q393, UC-Q394, UC-Q395, UC-Q400, UC-Q403, UC-Q407, UC-Q409, UC-Q412, UC-Q416, UC-Q418, UC-Q419, UC-Q420, UC-Q421, UC-Q422, UC-Q423, UC-Q424, UC-Q425, UC-Q426, UC-Q430, UC-Q433, UC-Q435, UC-Q438, UC-Q439, UC-Q443, UC-Q444, UC-Q445, UC-Q446
- `medulla-sdlc` (capability, sdlc): UC-Q2, UC-Q4, UC-Q5, UC-Q20, UC-Q29, UC-Q31, UC-Q32, UC-Q44, UC-Q61, UC-Q66, UC-Q70, UC-Q71, UC-Q74, UC-Q75, UC-Q78, UC-Q89, UC-Q90, UC-Q92, UC-Q107, UC-Q108, UC-Q111, UC-Q123, UC-Q124, UC-Q125, UC-Q129, UC-Q135, UC-Q140, UC-Q141, UC-Q144, UC-Q146
- `medulla-shacl` (capability, validation): UC-Q1, UC-Q3, UC-Q4, UC-Q5, UC-Q6, UC-Q8, UC-Q9, UC-Q10, UC-Q11, UC-Q13, UC-Q14, UC-Q15, UC-Q17, UC-Q18, UC-Q19, UC-Q20, UC-Q21, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q28, UC-Q29, UC-Q30, UC-Q42, UC-Q45, UC-Q46, UC-Q52, UC-Q54, UC-Q58, UC-Q62, UC-Q64, UC-Q72, UC-Q91, UC-Q100, UC-Q105, UC-Q106, UC-Q117, UC-Q118, UC-Q119, UC-Q147, UC-Q157, UC-Q168, UC-Q169, UC-Q170, UC-Q176, UC-Q177, UC-Q178, UC-Q179, UC-Q180, UC-Q181, UC-Q182, UC-Q183, UC-Q184, UC-Q185, UC-Q186, UC-Q192, UC-Q193, UC-Q194, UC-Q196, UC-Q218, UC-Q219, UC-Q221, UC-Q222, UC-Q233, UC-Q244, UC-Q245, UC-Q246, UC-Q255, UC-Q256, UC-Q258, UC-Q270, UC-Q273, UC-Q274, UC-Q278, UC-Q284, UC-Q286, UC-Q287, UC-Q291, UC-Q292, UC-Q305, UC-Q309, UC-Q310, UC-Q317, UC-Q325, UC-Q327, UC-Q328, UC-Q331, UC-Q340, UC-Q341, UC-Q346, UC-Q349, UC-Q350, UC-Q351, UC-Q356, UC-Q357, UC-Q358, UC-Q359, UC-Q360, UC-Q361, UC-Q362, UC-Q363, UC-Q364, UC-Q365, UC-Q366, UC-Q372, UC-Q373, UC-Q374, UC-Q375, UC-Q376, UC-Q377, UC-Q378, UC-Q379, UC-Q380, UC-Q381, UC-Q382, UC-Q383, UC-Q384, UC-Q385, UC-Q386, UC-Q387, UC-Q388, UC-Q398, UC-Q406, UC-Q407, UC-Q408, UC-Q409, UC-Q410, UC-Q411, UC-Q412, UC-Q413, UC-Q414, UC-Q437, UC-Q446, UC-Q447
- `medulla-shex` (capability, validation): UC-Q5, UC-Q9, UC-Q15, UC-Q20, UC-Q24, UC-Q29, UC-Q30
- `medulla-tsdb` (capability, time-series): UC-Q3, UC-Q5, UC-Q6, UC-Q9, UC-Q10, UC-Q11, UC-Q12, UC-Q13, UC-Q14, UC-Q17, UC-Q18, UC-Q19, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q26, UC-Q27, UC-Q29, UC-Q30, UC-Q38, UC-Q43, UC-Q45, UC-Q48, UC-Q51, UC-Q59, UC-Q60, UC-Q80, UC-Q85, UC-Q87, UC-Q88, UC-Q95, UC-Q110, UC-Q112, UC-Q114, UC-Q126, UC-Q130, UC-Q134, UC-Q138, UC-Q142, UC-Q149, UC-Q151, UC-Q152
- `medulla-tts-piper` (capability, audio): UC-Q5, UC-Q13
- `medulla-video` (capability, video): UC-Q5, UC-Q13, UC-Q22, UC-Q23, UC-Q27, UC-Q57
- `medulla-virtual-graph` (capability, federation): UC-Q4, UC-Q5, UC-Q9, UC-Q10, UC-Q11, UC-Q18, UC-Q19, UC-Q20, UC-Q25, UC-Q26, UC-Q29, UC-Q63, UC-Q73, UC-Q77, UC-Q79, UC-Q81, UC-Q98, UC-Q99, UC-Q101, UC-Q102, UC-Q109, UC-Q115, UC-Q116, UC-Q122, UC-Q133, UC-Q136, UC-Q137, UC-Q139, UC-Q143, UC-Q148, UC-Q150, UC-Q156, UC-Q158, UC-Q159, UC-Q161, UC-Q165, UC-Q169, UC-Q171, UC-Q172, UC-Q173, UC-Q174, UC-Q175, UC-Q182, UC-Q183, UC-Q191, UC-Q195, UC-Q199, UC-Q200, UC-Q209, UC-Q216, UC-Q217, UC-Q220, UC-Q223, UC-Q229, UC-Q234, UC-Q235, UC-Q236, UC-Q237, UC-Q238, UC-Q239, UC-Q240, UC-Q243, UC-Q248, UC-Q254, UC-Q257, UC-Q259, UC-Q265, UC-Q266, UC-Q269, UC-Q271, UC-Q272, UC-Q273, UC-Q274, UC-Q275, UC-Q276, UC-Q277, UC-Q278, UC-Q282, UC-Q283, UC-Q285, UC-Q290, UC-Q293, UC-Q299, UC-Q302, UC-Q306, UC-Q311, UC-Q312, UC-Q319, UC-Q322, UC-Q336, UC-Q337, UC-Q338, UC-Q339, UC-Q340, UC-Q341, UC-Q342, UC-Q343, UC-Q344, UC-Q345, UC-Q346, UC-Q347, UC-Q348, UC-Q349, UC-Q350, UC-Q351, UC-Q352, UC-Q353, UC-Q354, UC-Q355, UC-Q356, UC-Q359, UC-Q365, UC-Q367, UC-Q368, UC-Q369, UC-Q370, UC-Q371, UC-Q376, UC-Q379, UC-Q391, UC-Q392, UC-Q394, UC-Q397, UC-Q398, UC-Q399, UC-Q400, UC-Q401, UC-Q402, UC-Q403, UC-Q404, UC-Q405, UC-Q411, UC-Q413, UC-Q415, UC-Q416, UC-Q417, UC-Q420, UC-Q423, UC-Q425, UC-Q427, UC-Q428, UC-Q429, UC-Q435, UC-Q436, UC-Q437, UC-Q439, UC-Q440, UC-Q441, UC-Q442, UC-Q444, UC-Q447, UC-Q448
- `adguard-home-agent` (connector, network-security): UC-Q14, UC-Q58
- `agfields-mcp` (connector, agriculture): UC-Q9, UC-Q59, UC-Q154, UC-Q155, UC-Q156, UC-Q157, UC-Q158, UC-Q159, UC-Q160
- `air-quality-connector` (connector, air-quality): UC-Q5, UC-Q9, UC-Q60
- `ansible-tower-mcp` (connector, automation): UC-Q10, UC-Q29, UC-Q61, UC-Q161, UC-Q162, UC-Q163, UC-Q164, UC-Q165, UC-Q166, UC-Q167
- `archimate-mcp` (connector, enterprise-architecture): UC-Q4, UC-Q62, UC-Q168, UC-Q169, UC-Q170
- `archivebox-api` (connector, archiving): UC-Q6, UC-Q16, UC-Q27, UC-Q63, UC-Q161, UC-Q171, UC-Q172, UC-Q173, UC-Q174, UC-Q175
- `aris-mcp` (connector, enterprise-architecture): UC-Q4, UC-Q20, UC-Q64, UC-Q176, UC-Q177, UC-Q178, UC-Q179, UC-Q180, UC-Q181, UC-Q182, UC-Q183, UC-Q184, UC-Q185, UC-Q186
- `arr-mcp` (connector, media): UC-Q13, UC-Q65, UC-Q176, UC-Q187, UC-Q188, UC-Q189, UC-Q190, UC-Q191, UC-Q192, UC-Q193, UC-Q194, UC-Q195, UC-Q196, UC-Q197, UC-Q198, UC-Q199, UC-Q200, UC-Q201, UC-Q202, UC-Q203
- `atlassian-agent` (connector, project-management): UC-Q2, UC-Q19, UC-Q20, UC-Q66, UC-Q204, UC-Q205, UC-Q206
- `audio-transcriber` (connector, transcription): UC-Q13, UC-Q27, UC-Q67
- `audiobookshelf-mcp` (connector, audiobooks): UC-Q13, UC-Q68
- `bellwether-mcp` (connector, market-data): UC-Q18, UC-Q25, UC-Q69
- `caddy-mcp` (connector, network): UC-Q1, UC-Q14, UC-Q30, UC-Q70, UC-Q207, UC-Q208, UC-Q209, UC-Q210, UC-Q211
- `camunda-mcp` (connector, process): UC-Q4, UC-Q19, UC-Q71, UC-Q162, UC-Q168, UC-Q177, UC-Q187, UC-Q212, UC-Q213, UC-Q214, UC-Q215, UC-Q216, UC-Q217, UC-Q218, UC-Q219, UC-Q220, UC-Q221, UC-Q222, UC-Q223, UC-Q224, UC-Q225, UC-Q226, UC-Q227, UC-Q228, UC-Q229, UC-Q230, UC-Q231, UC-Q232
- `ciso-assistant-api` (connector, compliance): UC-Q1, UC-Q4, UC-Q15, UC-Q21, UC-Q30, UC-Q72, UC-Q233
- `clarity-api` (connector, analytics): UC-Q3, UC-Q18, UC-Q73, UC-Q234, UC-Q235, UC-Q236, UC-Q237, UC-Q238, UC-Q239, UC-Q240
- `cloudflare-mcp` (connector, network): UC-Q1, UC-Q14, UC-Q30, UC-Q74, UC-Q207
- `container-manager-mcp` (connector, deployment): UC-Q1, UC-Q21, UC-Q29, UC-Q75, UC-Q163, UC-Q188, UC-Q212, UC-Q241, UC-Q242, UC-Q243, UC-Q244, UC-Q245, UC-Q246, UC-Q247, UC-Q248, UC-Q249, UC-Q250, UC-Q251
- `craft-suite-api` (connector, making): UC-Q8, UC-Q9, UC-Q22, UC-Q24, UC-Q28, UC-Q76, UC-Q178, UC-Q189, UC-Q213, UC-Q241, UC-Q252, UC-Q253, UC-Q254, UC-Q255, UC-Q256, UC-Q257, UC-Q258, UC-Q259, UC-Q260, UC-Q261, UC-Q262, UC-Q263, UC-Q264, UC-Q265, UC-Q266, UC-Q267, UC-Q268
- `data-science-mcp` (connector, data-science): UC-Q3, UC-Q6, UC-Q10, UC-Q19, UC-Q29, UC-Q77, UC-Q169, UC-Q269
- `dockerhub-api` (connector, code-delivery): UC-Q1, UC-Q20, UC-Q21, UC-Q30, UC-Q78, UC-Q270
- `documentdb-mcp` (connector, data-platform): UC-Q2, UC-Q10, UC-Q29, UC-Q79, UC-Q271, UC-Q272, UC-Q273, UC-Q274, UC-Q275, UC-Q276, UC-Q277, UC-Q278
- `earth-observation-mcp` (connector, earth-observation): UC-Q5, UC-Q9, UC-Q12, UC-Q80
- `egeria-mcp` (connector, metadata): UC-Q4, UC-Q20, UC-Q81
- `emerald-exchange` (connector, markets): UC-Q3, UC-Q8, UC-Q9, UC-Q18, UC-Q25, UC-Q28, UC-Q30, UC-Q82, UC-Q154, UC-Q170, UC-Q179, UC-Q190, UC-Q208, UC-Q214, UC-Q234, UC-Q242, UC-Q252, UC-Q269, UC-Q279, UC-Q280, UC-Q281, UC-Q282, UC-Q283, UC-Q284, UC-Q285, UC-Q286, UC-Q287, UC-Q288, UC-Q289, UC-Q290, UC-Q291, UC-Q292, UC-Q293, UC-Q294, UC-Q295, UC-Q296, UC-Q297, UC-Q298, UC-Q299, UC-Q300, UC-Q301, UC-Q302, UC-Q303, UC-Q304, UC-Q305, UC-Q306, UC-Q307
- `erpnext-agent` (connector, erp): UC-Q3, UC-Q9, UC-Q18, UC-Q19, UC-Q25, UC-Q28, UC-Q83, UC-Q155, UC-Q180, UC-Q215, UC-Q253, UC-Q279, UC-Q308, UC-Q309, UC-Q310, UC-Q311, UC-Q312, UC-Q313, UC-Q314, UC-Q315, UC-Q316, UC-Q317
- `fan-manager` (connector, hardware): UC-Q14, UC-Q84
- `flight-sources-mcp` (connector, aviation): UC-Q5, UC-Q7, UC-Q9, UC-Q11, UC-Q12, UC-Q26, UC-Q85, UC-Q318
- `freshrss-agent` (connector, news): UC-Q6, UC-Q16, UC-Q86
- `frigate-mcp` (connector, home-security): UC-Q14, UC-Q22, UC-Q23, UC-Q24, UC-Q30, UC-Q87, UC-Q235, UC-Q280, UC-Q319, UC-Q320, UC-Q321, UC-Q322, UC-Q323
- `geo-news-mcp` (connector, geopolitics): UC-Q5, UC-Q9, UC-Q11, UC-Q26, UC-Q88
- `github-agent` (connector, code-delivery): UC-Q1, UC-Q2, UC-Q20, UC-Q21, UC-Q29, UC-Q30, UC-Q89, UC-Q204, UC-Q324, UC-Q325, UC-Q326
- `gitlab-api` (connector, code-delivery): UC-Q2, UC-Q6, UC-Q20, UC-Q90, UC-Q205, UC-Q308, UC-Q324, UC-Q327, UC-Q328, UC-Q329
- `global-law-connector` (connector, legal): UC-Q15, UC-Q91
- `grafana-mcp` (connector, observability): UC-Q10, UC-Q14, UC-Q19, UC-Q20, UC-Q23, UC-Q29, UC-Q92, UC-Q330
- `gramps-mcp` (connector, genealogy): UC-Q7, UC-Q16, UC-Q27, UC-Q93, UC-Q331
- `hdhomerun-mcp` (connector, television): UC-Q13, UC-Q27, UC-Q94, UC-Q332
- `home-assistant-agent` (connector, home): UC-Q5, UC-Q7, UC-Q14, UC-Q17, UC-Q22, UC-Q23, UC-Q24, UC-Q95, UC-Q164
- `immich-api` (connector, photos): UC-Q7, UC-Q13, UC-Q16, UC-Q27, UC-Q96
- `jellyfin-mcp` (connector, media): UC-Q7, UC-Q13, UC-Q27, UC-Q97, UC-Q281, UC-Q333, UC-Q334, UC-Q335, UC-Q336
- `jena-mcp` (connector, retrieval): UC-Q6, UC-Q98, UC-Q156, UC-Q209, UC-Q216, UC-Q254, UC-Q271, UC-Q282, UC-Q337, UC-Q338, UC-Q339, UC-Q340, UC-Q341, UC-Q342, UC-Q343, UC-Q344, UC-Q345, UC-Q346, UC-Q347, UC-Q348
- `kafka-mcp` (connector, data-platform): UC-Q2, UC-Q10, UC-Q19, UC-Q29, UC-Q99, UC-Q191, UC-Q217, UC-Q243, UC-Q272, UC-Q283, UC-Q337, UC-Q349, UC-Q350, UC-Q351, UC-Q352, UC-Q353, UC-Q354, UC-Q355, UC-Q356
- `keycloak-agent` (connector, identity): UC-Q1, UC-Q21, UC-Q30, UC-Q100, UC-Q192, UC-Q218, UC-Q255, UC-Q284, UC-Q309, UC-Q327, UC-Q331, UC-Q357, UC-Q358, UC-Q359, UC-Q360, UC-Q361, UC-Q362, UC-Q363, UC-Q364, UC-Q365, UC-Q366
- `lakekeeper-mcp` (connector, data-platform): UC-Q10, UC-Q29, UC-Q101, UC-Q338, UC-Q367
- `langfuse-agent` (connector, agent-operations): UC-Q2, UC-Q19, UC-Q20, UC-Q29, UC-Q102, UC-Q236, UC-Q285, UC-Q319, UC-Q368, UC-Q369, UC-Q370, UC-Q371
- `launches-mcp` (connector, space): UC-Q12, UC-Q103
- `lean-mcp` (connector, proof): UC-Q6, UC-Q20, UC-Q104
- `leanix-agent` (connector, enterprise-architecture): UC-Q4, UC-Q20, UC-Q105, UC-Q193, UC-Q244, UC-Q286, UC-Q357, UC-Q372, UC-Q373, UC-Q374, UC-Q375
- `legal-peripherals-mcp` (connector, legal): UC-Q15, UC-Q21, UC-Q30, UC-Q106, UC-Q157, UC-Q181, UC-Q194, UC-Q219, UC-Q245, UC-Q256, UC-Q287, UC-Q310, UC-Q349, UC-Q358, UC-Q376, UC-Q377, UC-Q378, UC-Q379, UC-Q380, UC-Q381, UC-Q382, UC-Q383, UC-Q384, UC-Q385, UC-Q386, UC-Q387, UC-Q388
- `lgtm-mcp` (connector, code-delivery): UC-Q1, UC-Q2, UC-Q20, UC-Q30, UC-Q107, UC-Q237, UC-Q288, UC-Q320, UC-Q333, UC-Q368, UC-Q389, UC-Q390, UC-Q391, UC-Q392, UC-Q393
- `listmonk-api` (connector, communication): UC-Q7, UC-Q9, UC-Q17, UC-Q30, UC-Q108
- `lucerna-mcp` (connector, search): UC-Q16, UC-Q109, UC-Q171
- `maritime-ais-mcp` (connector, maritime): UC-Q11, UC-Q26, UC-Q110, UC-Q318
- `mattermost-mcp` (connector, communication): UC-Q1, UC-Q2, UC-Q5, UC-Q11, UC-Q19, UC-Q20, UC-Q21, UC-Q23, UC-Q29, UC-Q30, UC-Q111, UC-Q289, UC-Q394, UC-Q395
- `mealie-mcp` (connector, nutrition): UC-Q7, UC-Q17, UC-Q112, UC-Q396
- `media-downloader` (connector, media-acquisition): UC-Q13, UC-Q27, UC-Q113, UC-Q332
- `microsoft-agent` (connector, productivity): UC-Q3, UC-Q4, UC-Q7, UC-Q15, UC-Q17, UC-Q21, UC-Q30, UC-Q114, UC-Q397
- `nextcloud-agent` (connector, files): UC-Q3, UC-Q7, UC-Q9, UC-Q13, UC-Q15, UC-Q17, UC-Q21, UC-Q28, UC-Q115, UC-Q182, UC-Q195, UC-Q220, UC-Q257, UC-Q290, UC-Q311, UC-Q339, UC-Q359, UC-Q376, UC-Q394, UC-Q397, UC-Q398, UC-Q399, UC-Q400, UC-Q401, UC-Q402, UC-Q403, UC-Q404, UC-Q405
- `objectstore-mcp` (connector, data-platform): UC-Q10, UC-Q29, UC-Q116
- `okta-agent` (connector, identity): UC-Q1, UC-Q4, UC-Q21, UC-Q30, UC-Q117, UC-Q196, UC-Q221, UC-Q246, UC-Q273, UC-Q291, UC-Q328, UC-Q350, UC-Q360, UC-Q377, UC-Q406, UC-Q407
- `onetrust-api` (connector, privacy): UC-Q1, UC-Q4, UC-Q15, UC-Q21, UC-Q30, UC-Q118, UC-Q222, UC-Q258, UC-Q292, UC-Q340, UC-Q361, UC-Q372, UC-Q378, UC-Q398, UC-Q408, UC-Q409, UC-Q410
- `openbao-mcp` (connector, secrets): UC-Q1, UC-Q21, UC-Q30, UC-Q119, UC-Q274, UC-Q325, UC-Q341, UC-Q351, UC-Q411, UC-Q412, UC-Q413, UC-Q414
- `orbital-catalog-mcp` (connector, space): UC-Q5, UC-Q9, UC-Q12, UC-Q120
- `owncast-agent` (connector, streaming): UC-Q13, UC-Q121
- `paperless-ngx-mcp` (connector, documents): UC-Q3, UC-Q9, UC-Q15, UC-Q18, UC-Q24, UC-Q27, UC-Q28, UC-Q122, UC-Q158, UC-Q183, UC-Q223, UC-Q259, UC-Q293, UC-Q312, UC-Q379, UC-Q399, UC-Q415, UC-Q416, UC-Q417
- `plane-agent` (connector, project-management): UC-Q2, UC-Q3, UC-Q4, UC-Q5, UC-Q6, UC-Q9, UC-Q19, UC-Q20, UC-Q29, UC-Q123, UC-Q206, UC-Q326, UC-Q329, UC-Q418
- `portainer-agent` (connector, deployment): UC-Q1, UC-Q10, UC-Q21, UC-Q29, UC-Q124, UC-Q172, UC-Q197, UC-Q224, UC-Q260, UC-Q362, UC-Q400, UC-Q419, UC-Q420, UC-Q421
- `postiz-agent` (connector, communication): UC-Q9, UC-Q17, UC-Q30, UC-Q125, UC-Q225, UC-Q238, UC-Q261, UC-Q294, UC-Q313, UC-Q321, UC-Q334, UC-Q369, UC-Q389, UC-Q422, UC-Q423, UC-Q424, UC-Q425, UC-Q426
- `public-cameras-mcp` (connector, cameras): UC-Q5, UC-Q9, UC-Q11, UC-Q26, UC-Q126
- `pulselink-mcp` (connector, research): UC-Q16, UC-Q127, UC-Q295, UC-Q335, UC-Q390, UC-Q422, UC-Q427
- `qbittorrent-agent` (connector, media-acquisition): UC-Q13, UC-Q128, UC-Q173, UC-Q198, UC-Q226, UC-Q247, UC-Q262, UC-Q296, UC-Q352, UC-Q363, UC-Q380, UC-Q401, UC-Q406, UC-Q418, UC-Q419, UC-Q428, UC-Q429, UC-Q430, UC-Q431
- `repository-manager` (connector, code-delivery): UC-Q6, UC-Q20, UC-Q129
- `rom-manager` (connector, retro-gaming): UC-Q13, UC-Q130
- `salesforce-agent` (connector, crm): UC-Q2, UC-Q3, UC-Q4, UC-Q9, UC-Q18, UC-Q20, UC-Q25, UC-Q28, UC-Q30, UC-Q131, UC-Q364, UC-Q373, UC-Q381, UC-Q408, UC-Q432
- `scholarx` (connector, research): UC-Q6, UC-Q12, UC-Q16, UC-Q22, UC-Q24, UC-Q132, UC-Q184, UC-Q227, UC-Q263, UC-Q297, UC-Q314, UC-Q382, UC-Q402, UC-Q415, UC-Q433, UC-Q434
- `searxng-mcp` (connector, search): UC-Q6, UC-Q16, UC-Q133, UC-Q275, UC-Q342, UC-Q353, UC-Q411, UC-Q435, UC-Q436, UC-Q437
- `seismic-events-mcp` (connector, seismic): UC-Q5, UC-Q9, UC-Q134
- `servicenow-api` (connector, service-management): UC-Q1, UC-Q2, UC-Q4, UC-Q19, UC-Q20, UC-Q21, UC-Q29, UC-Q30, UC-Q135, UC-Q185, UC-Q228, UC-Q233, UC-Q264, UC-Q298, UC-Q315, UC-Q330, UC-Q383, UC-Q395, UC-Q403, UC-Q416, UC-Q433, UC-Q438
- `spark-mcp` (connector, data-platform): UC-Q10, UC-Q29, UC-Q136, UC-Q165, UC-Q199, UC-Q229, UC-Q248, UC-Q265, UC-Q365, UC-Q404, UC-Q420, UC-Q428, UC-Q439
- `sql-mcp` (connector, data-platform): UC-Q2, UC-Q4, UC-Q10, UC-Q19, UC-Q29, UC-Q137, UC-Q440
- `static-infra-content` (connector, infrastructure-reference): UC-Q11, UC-Q138
- `stirlingpdf-agent` (connector, documents): UC-Q3, UC-Q9, UC-Q15, UC-Q24, UC-Q28, UC-Q139, UC-Q200, UC-Q266, UC-Q299, UC-Q429, UC-Q441, UC-Q442
- `systems-manager` (connector, systems): UC-Q5, UC-Q14, UC-Q23, UC-Q140, UC-Q166, UC-Q174, UC-Q201, UC-Q249, UC-Q267, UC-Q300, UC-Q374, UC-Q443
- `technitium-dns-mcp` (connector, network): UC-Q1, UC-Q14, UC-Q30, UC-Q141, UC-Q175, UC-Q202, UC-Q210, UC-Q230, UC-Q250, UC-Q276, UC-Q301, UC-Q343, UC-Q354, UC-Q375, UC-Q384, UC-Q407, UC-Q412, UC-Q421, UC-Q430, UC-Q435, UC-Q443, UC-Q444, UC-Q445, UC-Q446
- `transit-mobility-mcp` (connector, mobility): UC-Q5, UC-Q7, UC-Q9, UC-Q11, UC-Q17, UC-Q26, UC-Q142
- `trino-connector` (connector, federation): UC-Q10, UC-Q29, UC-Q143, UC-Q277, UC-Q302, UC-Q336, UC-Q344, UC-Q355, UC-Q367, UC-Q391, UC-Q413, UC-Q423, UC-Q427, UC-Q436, UC-Q441, UC-Q444, UC-Q447
- `tunnel-manager` (connector, remote-access): UC-Q10, UC-Q14, UC-Q21, UC-Q23, UC-Q29, UC-Q30, UC-Q144, UC-Q167, UC-Q211, UC-Q231, UC-Q251, UC-Q303, UC-Q385, UC-Q409, UC-Q439, UC-Q445
- `twenty-mcp` (connector, crm): UC-Q2, UC-Q3, UC-Q9, UC-Q18, UC-Q30, UC-Q145, UC-Q186, UC-Q232, UC-Q268, UC-Q304, UC-Q316, UC-Q345, UC-Q386, UC-Q405, UC-Q410, UC-Q417, UC-Q424, UC-Q434, UC-Q438
- `uptime-kuma-agent` (connector, observability): UC-Q1, UC-Q2, UC-Q10, UC-Q14, UC-Q19, UC-Q20, UC-Q23, UC-Q29, UC-Q146
- `vaultwarden-mcp` (connector, secrets): UC-Q1, UC-Q21, UC-Q30, UC-Q147, UC-Q270, UC-Q278, UC-Q305, UC-Q317, UC-Q346, UC-Q356, UC-Q366, UC-Q387, UC-Q414, UC-Q437, UC-Q446, UC-Q447
- `vector-mcp` (connector, retrieval): UC-Q6, UC-Q148, UC-Q440
- `weather-observations-mcp` (connector, weather): UC-Q5, UC-Q7, UC-Q9, UC-Q11, UC-Q17, UC-Q26, UC-Q149
- `webarchiver` (connector, archiving): UC-Q6, UC-Q16, UC-Q27, UC-Q150, UC-Q159, UC-Q239, UC-Q306, UC-Q322, UC-Q347, UC-Q370, UC-Q392, UC-Q425, UC-Q448
- `wger-agent` (connector, fitness): UC-Q7, UC-Q17, UC-Q151, UC-Q160, UC-Q203, UC-Q240, UC-Q307, UC-Q323, UC-Q348, UC-Q371, UC-Q388, UC-Q393, UC-Q396, UC-Q426, UC-Q431, UC-Q432, UC-Q442, UC-Q448
- `wildfire-firms-mcp` (connector, wildfire): UC-Q5, UC-Q9, UC-Q152
- `world-reference-mcp` (connector, reference-data): UC-Q6, UC-Q16, UC-Q22, UC-Q24, UC-Q153

## Agent coverage

Every arbora out-of-the-box agent has at least one question (ORG-CATALOGUE-R012.2); every connector has at least one single-connector question drawn from its own agent prompt and record classes (UC-Q58..UC-Q153).

- `arbora/prompts/builtin-chief-of-staff`: UC-Q41
- `arbora/prompts/builtin-context-steward`: UC-Q42
- `arbora/prompts/builtin-data-federation`: UC-Q9
- `arbora/prompts/builtin-deal-scout`: UC-Q43
- `arbora/prompts/builtin-decision-rank`: UC-Q3, UC-Q5, UC-Q6, UC-Q9, UC-Q18, UC-Q20, UC-Q22, UC-Q23, UC-Q24, UC-Q25, UC-Q29
- `arbora/prompts/builtin-dev-copilot`: UC-Q31, UC-Q32, UC-Q44
- `arbora/prompts/builtin-fleet-ops`: UC-Q33, UC-Q34, UC-Q37, UC-Q38, UC-Q45
- `arbora/prompts/builtin-forge`: UC-Q35, UC-Q36, UC-Q39, UC-Q46
- `arbora/prompts/builtin-inbox-triage`: UC-Q47
- `arbora/prompts/builtin-job-scout`: UC-Q48
- `arbora/prompts/builtin-legal-claims-counsel`: UC-Q49
- `arbora/prompts/builtin-life-admin`: UC-Q50
- `arbora/prompts/builtin-money-sentinel`: UC-Q40, UC-Q51
- `arbora/prompts/builtin-policy`: UC-Q18
- `arbora/prompts/builtin-privacy-guardian`: UC-Q52
- `arbora/prompts/builtin-radar-briefing`: UC-Q53
- `arbora/prompts/builtin-rebuild-kit`: UC-Q54
- `arbora/prompts/builtin-research-analyst`: UC-Q55
- `arbora/prompts/builtin-risk-exposure`: UC-Q9, UC-Q26
- `arbora/prompts/builtin-seller-growth`: UC-Q56
- `arbora/prompts/builtin-studio`: UC-Q57
- `arbora/prompts/builtin-watch`: UC-Q9, UC-Q22, UC-Q26
