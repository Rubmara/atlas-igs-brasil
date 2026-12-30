# Atlas das Indicações Geográficas Brasileiras | Brazilian Geographical Indications Atlas

**Versão / Version 1.0.0 · DOI: [10.5281/zenodo.25810482](https://doi.org/10.5281/zenodo.25810482)**

## Como citar | How to cite

Oliveira, R. K., & Bernardi, G. V. (2026). Brazilian Geographical Indications Geospatial Database and Interactive Atlas (Version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25810482

Na reutilização abrangida pela licença, atribua os autores, identifique a versão e o DOI, informe a licença e indique modificações. Cite também as fontes institucionais pertinentes conforme seus próprios termos. A atribuição não implica endosso dos autores. / For reuse covered by the license, credit the authors, identify the version and DOI, include the license notice and indicate modifications. Also cite relevant institutional sources under their own terms. Attribution does not imply endorsement by the authors. See [citation and attribution](metadata/CITATION.md) and [licensing](LICENSING.md).

## Licença | License

**[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** — As contribuições originais dos autores à base (estrutura, harmonização, representações territoriais aproximadas e resultados analíticos próprios, na medida dos direitos que detêm), à documentação e às visualizações autorais são licenciadas sob Creative Commons Atribuição 4.0 Internacional (CC BY 4.0). Dados, documentos, imagens e outros materiais de terceiros mantêm suas próprias condições de uso; esta licença não concede direitos sobre esses materiais. O código de software e as bibliotecas não estão abrangidos por esta concessão; as licenças de componentes de terceiros permanecem aplicáveis.

The authors’ original contributions to the dataset (structure, harmonization, approximate territorial representations and original analytical results, to the extent of the rights they hold), documentation and original visualizations are licensed under Creative Commons Attribution 4.0 International (CC BY 4.0). Third-party data, documents, images and other materials remain subject to their own terms; this license does not grant rights in those materials. Software code and libraries are outside this grant; existing third-party component licenses continue to apply.

[Nota de licença](LICENSE) · [Licensing and source conditions](LICENSING.md) · [Zenodo metadata](metadata/ZENODO.md)

## Português
Base geoespacial de 175 registros brasileiros (140 IP, 35 DO), 13 categorias, 2.405 vínculos IG–município, 1.946 municípios vinculados distintos e séries de uso e cobertura da terra de 1985 a 2025 (7.175 registros IG–ano). A base municipal contém 5.570 municípios.

**Nota territorial:** os polígonos são simplificados; territórios de diferentes registros podem coincidir ou sobrepor-se.

### Arquivos
- [Shapefile completo](data/IGs_175_shapefile.zip): extraia todos os arquivos na mesma pasta, incluindo tabela completa e mapa de campos.
- [GeoPackage](data/IGs_175.gpkg): recomendado para GIS; camada gi_footprints, 41 atributos.
- [GeoJSON](data/IGs_175_web.geojson): original de visualização.
- [Atributos completos CSV](data/IGs_175_attributes.csv): chave gi_id.
- [Tabelas](data/tables/): cadastro, vínculos, indicadores municipais, série anual e comparação.
- [Atlas HTML](docs/index.html): abra localmente mantendo a pasta docs/downloads junto ao HTML.

SRC WGS 84 (EPSG:4326; longitude/latitude no GeoJSON). DBF possui 40 campos abreviados; observacoes está integralmente no GeoPackage, GeoJSON e CSV. Não foram produzidas geometrias mais detalhadas nem alterados os dados originais.

[Metodologia](metadata/METHODOLOGY.md) · [Dicionário](metadata/data_dictionary.csv) · [Campos DBF](metadata/shapefile_field_map.csv) · [Auditoria](validation/VALIDATION.md) · [Licenciamento](LICENSING.md) · [Histórico](CHANGELOG.md).

**Autores:** Rubmara Ketzer Oliveira ([ORCID](https://orcid.org/0000-0001-6963-3074)) e Gustavo Verruma Bernardi ([ORCID](https://orcid.org/0000-0003-2614-7361)). Autora correspondente: rubmara@usp.br.

**Financiamento:** São Paulo Research Foundation (FAPESP), grants 2023/10119-7, 2024/17498-6 and 2025/09147-1.

[Afiliações completas](metadata/AUTHORS.md) · [Fontes e referências](metadata/SOURCES.md). MapBiomas Coleção 11 (30 m), série 1985–2025, estatísticas municipais COVERAGE_11.

Os polígonos disponibilizados nesta base não correspondem às delimitações geográficas oficiais das Indicações Geográficas (IGs) brasileiras. Trata-se de representações territoriais aproximadas, desenvolvidas no âmbito de um estudo científico a partir da agregação das malhas municipais do IBGE, considerando os municípios identificados nas informações disponibilizadas pelo Instituto Nacional da Propriedade Industrial (INPI), pelo Ministério da Agricultura e Pecuária (MAPA) e pelo Serviço Brasileiro de Apoio às Micro e Pequenas Empresas (SEBRAE).

Essas representações foram elaboradas para subsidiar análises territoriais, ambientais e socioeconômicas, não devendo ser utilizadas para fins legais, regulatórios, de certificação, fiscalização, elegibilidade de propriedades ou em substituição às delimitações oficiais das Indicações Geográficas.

## English
Integrated geospatial dataset of 175 Brazilian GI registrations (140 indications of provenance, 35 designations of origin), 13 categories, 2,405 GI–municipality links, 1,946 distinct linked municipalities and annual land-use/cover series for 1985–2025 (7,175 GI-year rows). Municipal tables cover 5,570 municipalities.

**Spatial note:** polygons are simplified; territories of different registrations may overlap or coincide.

### Downloads
- [Complete Shapefile](data/IGs_175_shapefile.zip): extract all sidecar files, full attributes and field mapping together.
- [GeoPackage](data/IGs_175.gpkg): preferred GIS format; gi_footprints layer, all 41 attributes.
- [GeoJSON](data/IGs_175_web.geojson): original display geometry.
- [Full attributes CSV](data/IGs_175_attributes.csv): join on gi_id.
- [Tables](data/tables/): registry, municipal links and indicators, annual series and comparison.
- [Interactive Atlas](docs/index.html): open locally with docs/downloads alongside the HTML.

WGS 84 (EPSG:4326); longitude/latitude in GeoJSON. DBF contains 40 abbreviated fields; complete long notes are in GeoPackage, GeoJSON and CSV. No higher-resolution geometry or modified source data were generated.

[Methods](metadata/METHODOLOGY.md) · [Dictionary](metadata/data_dictionary.csv) · [DBF mapping](metadata/shapefile_field_map.csv) · [Validation](validation/VALIDATION.md) · [Licensing](LICENSING.md) · [Changelog](CHANGELOG.md).

**Authors:** Rubmara Ketzer Oliveira and Gustavo Verruma Bernardi (University of São Paulo). Corresponding author: rubmara@usp.br.

**Funding:** São Paulo Research Foundation (FAPESP), grants 2023/10119-7, 2024/17498-6 and 2025/09147-1.

[Full affiliations and ORCIDs](metadata/AUTHORS.md) · [Sources and references](metadata/SOURCES.md). MapBiomas Collection 11 (30 m), 1985–2025, municipal COVERAGE_11 statistics.

The polygons provided in this dataset do not represent the official geographical boundaries of Brazilian Geographical Indications (GIs). They are approximate territorial representations developed as part of a scientific study by aggregating IBGE municipal boundaries according to the municipalities identified in information provided by the National Institute of Industrial Property (INPI), the Ministry of Agriculture and Livestock (MAPA), and the Brazilian Micro and Small Business Support Service (SEBRAE).

These spatial representations were developed to support territorial, environmental, and socioeconomic analyses and should not be used for legal, regulatory, certification, enforcement or property eligibility purposes or as substitutes for official GI boundaries.
