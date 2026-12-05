"""مولّد تلقائياً — مكتبة titiler_core لـ APL.

مكتبة titiler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية titiler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TITILER_CORE_FUNCS = {
    "تيتيلير_كور_الجوريثم_أساس_أساس_الجوريثم": "titiler.core.algorithm.base.BaseAlgorithm",
    "تيتيلير_كور_الجوريثم_أساس_الجوريثم_ريف": "titiler.core.algorithm.base.AlgorithmRef",
    "تيتيلير_كور_الجوريثم_أساس_الجوريثم_ميتاداتا": "titiler.core.algorithm.base.AlgorithmMetadata",
    "تيتيلير_كور_الجوريثم_أساس_الجوريثمت_قائمة": "titiler.core.algorithm.base.AlgorithmtList",
    "تيتيلير_كور_الجوريثم_الجوريثمس": "titiler.core.algorithm.Algorithms",
    "تيتيلير_كور_الجوريثم_الجوريثمس_جلب": "titiler.core.algorithm.Algorithms.get",
    "تيتيلير_كور_الجوريثم_الجوريثمس_ريجيستير": "titiler.core.algorithm.Algorithms.register",
    "تيتيلير_كور_الجوريثم_الجوريثمس_قائمة": "titiler.core.algorithm.Algorithms.list",
    "تيتيلير_كور_الجوريثم_ديم_تيراريوم": "titiler.core.algorithm.dem.Terrarium",
    "تيتيلير_كور_الجوريثم_ديم_تيرين_RGB": "titiler.core.algorithm.dem.TerrainRGB",
    "تيتيلير_كور_الجوريثم_ديم_سلوب": "titiler.core.algorithm.dem.Slope",
    "تيتيلير_كور_الجوريثم_ديم_كونتاورس": "titiler.core.algorithm.dem.Contours",
    "تيتيلير_كور_الجوريثم_ديم_هيل_شاد": "titiler.core.algorithm.dem.HillShade",
    "تيتيلير_كور_الجوريثم_فهرس_نورماليزيد_فهرس": "titiler.core.algorithm.index.NormalizedIndex",
    "تيتيلير_كور_الجوريثم_وبس_سيل": "titiler.core.algorithm.ops.Ceil",
    "تيتيلير_كور_الجوريثم_وبس_فلور": "titiler.core.algorithm.ops.Floor",
    "تيتيلير_كور_الجوريثم_وبس_كاست_إلى_صحيح": "titiler.core.algorithm.ops.CastToInt",
    "تيتيلير_كور_الجوريثم_يماج_إلى_بيتونال": "titiler.core.algorithm.image.ToBitonal",
    "تيتيلير_كور_الجوريثم_يماج_إلى_جري_سكال": "titiler.core.algorithm.image.ToGrayScale",
    "تيتيلير_كور_تيليميتري_أضف_سبان_اتريبوتيس": "titiler.core.telemetry.add_span_attributes",
    "تيتيلير_كور_تيليميتري_سبان_غلاف": "titiler.core.telemetry.SpanWrapper",
    "تيتيلير_كور_تيليميتري_سبان_غلاف_ريكورد_استثناء": "titiler.core.telemetry.SpanWrapper.record_exception",
    "تيتيلير_كور_تيليميتري_سبان_غلاف_ضبط_اتريبوتيس": "titiler.core.telemetry.SpanWrapper.set_attributes",
    "تيتيلير_كور_تيليميتري_سطّح_قاموس": "titiler.core.telemetry.flatten_dict",
    "تيتيلير_كور_تيليميتري_فاكتوري_تراك": "titiler.core.telemetry.factory_trace",
    "تيتيلير_كور_تيليميتري_وبيراتيون_تراسير": "titiler.core.telemetry.operation_tracer",
    "تيتيلير_كور_ديبيندينسيس_CRS_بارامس": "titiler.core.dependencies.CRSParams",
    "تيتيلير_كور_ديبيندينسيس_OGC_مابس_بارامس": "titiler.core.dependencies.OGCMapsParams",
    "تيتيلير_كور_ديبيندينسيس_إحصاءات_بارامس": "titiler.core.dependencies.StatisticsParams",
    "تيتيلير_كور_ديبيندينسيس_إنشاء_كولورماب_ديبيندينسي": "titiler.core.dependencies.create_colormap_dependency",
    "تيتيلير_كور_ديبيندينسيس_اسيتس_بارامس": "titiler.core.dependencies.AssetsParams",
    "تيتيلير_كور_ديبيندينسيس_اسيتس_يكسبر_بارامس": "titiler.core.dependencies.AssetsExprParams",
    "تيتيلير_كور_ديبيندينسيس_افتراضي_ديبيندينسي": "titiler.core.dependencies.DefaultDependency",
    "تيتيلير_كور_ديبيندينسيس_افتراضي_ديبيندينسي_اس_قاموس": "titiler.core.dependencies.DefaultDependency.as_dict",
    "تيتيلير_كور_ديبيندينسيس_بريفيو_بارامس": "titiler.core.dependencies.PreviewParams",
    "تيتيلير_كور_ديبيندينسيس_بوفير_بارامس": "titiler.core.dependencies.BufferParams",
    "تيتيلير_كور_ديبيندينسيس_بيدكس_بارامس": "titiler.core.dependencies.BidxParams",
    "تيتيلير_كور_ديبيندينسيس_بيدكس_يكسبر_بارامس": "titiler.core.dependencies.BidxExprParams",
    "تيتيلير_كور_ديبيندينسيس_تيل_بارامس": "titiler.core.dependencies.TileParams",
    "تيتيلير_كور_ديبيندينسيس_جزء_فيتور_بارامس": "titiler.core.dependencies.PartFeatureParams",
    "تيتيلير_كور_ديبيندينسيس_داتاسيت_بارامس": "titiler.core.dependencies.DatasetParams",
    "تيتيلير_كور_ديبيندينسيس_داتاسيت_مسار_بارامس": "titiler.core.dependencies.DatasetPathParams",
    "تيتيلير_كور_ديبيندينسيس_دست_CRS_بارامس": "titiler.core.dependencies.DstCRSParams",
    "تيتيلير_كور_ديبيندينسيس_رينديرينج_بارامس": "titiler.core.dependencies.RenderingParams",
    "تيتيلير_كور_ديبيندينسيس_زومس_بارامس": "titiler.core.dependencies.ZoomsParams",
    "تيتيلير_كور_ديبيندينسيس_كورد_CRS_بارامس": "titiler.core.dependencies.CoordCRSParams",
    "تيتيلير_كور_ديبيندينسيس_كوفير_سكال_بارامس": "titiler.core.dependencies.CoverScaleParams",
    "تيتيلير_كور_ديبيندينسيس_هيستوجرام_بارامس": "titiler.core.dependencies.HistogramParams",
    "تيتيلير_كور_ديبيندينسيس_يكسبريسيون_بارامس": "titiler.core.dependencies.ExpressionParams",
    "تيتيلير_كور_ديبيندينسيس_يماج_رينديرينج_بارامس": "titiler.core.dependencies.ImageRenderingParams",
    "تيتيلير_كور_راوتينج_أضف_راوت_ديبيندينسيس": "titiler.core.routing.add_route_dependencies",
    "تيتيلير_كور_راوتينج_يندبوينت_سكوب": "titiler.core.routing.EndpointScope",
    "تيتيلير_كور_ريساورسيس_ريسبونسيس_JSON_ريسبونس": "titiler.core.resources.responses.JSONResponse",
    "تيتيلير_كور_ريساورسيس_ريسبونسيس_JSON_ريسبونس_ريندير": "titiler.core.resources.responses.JSONResponse.render",
    "تيتيلير_كور_ريساورسيس_ريسبونسيس_XML_ريسبونس": "titiler.core.resources.responses.XMLResponse",
    "تيتيلير_كور_ريساورسيس_ريسبونسيس_جيو_JSON_ريسبونس": "titiler.core.resources.responses.GeoJSONResponse",
    "تيتيلير_كور_ريساورسيس_ريسبونسيس_نومبي_ينكودير": "titiler.core.resources.responses.NumpyEncoder",
    "تيتيلير_كور_ريساورسيس_ريسبونسيس_نومبي_ينكودير_افتراضي": "titiler.core.resources.responses.NumpyEncoder.default",
    "تيتيلير_كور_ريساورسيس_ينومس_ميديا_نوع": "titiler.core.resources.enums.MediaType",
    "تيتيلير_كور_ريساورسيس_ينومس_وبتيونال_هيدير": "titiler.core.resources.enums.OptionalHeader",
    "تيتيلير_كور_ريساورسيس_ينومس_يماج_دريفير": "titiler.core.resources.enums.ImageDriver",
    "تيتيلير_كور_ريساورسيس_ينومس_يماج_نوع": "titiler.core.resources.enums.ImageType",
    "تيتيلير_كور_فاكتوري_TMS_فاكتوري": "titiler.core.factory.TMSFactory",
    "تيتيلير_كور_فاكتوري_TMS_فاكتوري_ريجيستير_راوتيس": "titiler.core.factory.TMSFactory.register_routes",
    "تيتيلير_كور_فاكتوري_أساس_فاكتوري": "titiler.core.factory.BaseFactory",
    "تيتيلير_كور_فاكتوري_أساس_فاكتوري_أضف_تيليميتري": "titiler.core.factory.BaseFactory.add_telemetry",
    "تيتيلير_كور_فاكتوري_أساس_فاكتوري_أضف_راوت_ديبيندينسيس": "titiler.core.factory.BaseFactory.add_route_dependencies",
    "تيتيلير_كور_فاكتوري_أساس_فاكتوري_ريجيستير_راوتيس": "titiler.core.factory.BaseFactory.register_routes",
    "تيتيلير_كور_فاكتوري_أساس_فاكتوري_ورل_فور": "titiler.core.factory.BaseFactory.url_for",
    "تيتيلير_كور_فاكتوري_الجوريثم_فاكتوري": "titiler.core.factory.AlgorithmFactory",
    "تيتيلير_كور_فاكتوري_الجوريثم_فاكتوري_ريجيستير_راوتيس": "titiler.core.factory.AlgorithmFactory.register_routes",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري": "titiler.core.factory.TilerFactory",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_إحصاءات": "titiler.core.factory.TilerFactory.statistics",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_بريفيو": "titiler.core.factory.TilerFactory.preview",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_بوينت": "titiler.core.factory.TilerFactory.point",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_تيل": "titiler.core.factory.TilerFactory.tile",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_تيليجسون": "titiler.core.factory.TilerFactory.tilejson",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_تيليسيتس": "titiler.core.factory.TilerFactory.tilesets",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_جزء": "titiler.core.factory.TilerFactory.part",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_ريجيستير_راوتيس": "titiler.core.factory.TilerFactory.register_routes",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_طبّق_فيوير": "titiler.core.factory.TilerFactory.map_viewer",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_معلومات": "titiler.core.factory.TilerFactory.info",
    "تيتيلير_كور_فاكتوري_تيلير_فاكتوري_وجك_مابس": "titiler.core.factory.TilerFactory.ogc_maps",
    "تيتيلير_كور_فاكتوري_فاكتوري_يكستينسيون": "titiler.core.factory.FactoryExtension",
    "تيتيلير_كور_فاكتوري_فاكتوري_يكستينسيون_ريجيستير": "titiler.core.factory.FactoryExtension.register",
    "تيتيلير_كور_فاكتوري_كولور_طبّق_فاكتوري": "titiler.core.factory.ColorMapFactory",
    "تيتيلير_كور_فاكتوري_كولور_طبّق_فاكتوري_ريجيستير_راوتيس": "titiler.core.factory.ColorMapFactory.register_routes",
    "تيتيلير_كور_فاكتوري_مولتي_أساس_تيلير_فاكتوري": "titiler.core.factory.MultiBaseTilerFactory",
    "تيتيلير_كور_فاكتوري_مولتي_أساس_تيلير_فاكتوري_إحصاءات": "titiler.core.factory.MultiBaseTilerFactory.statistics",
    "تيتيلير_كور_فاكتوري_مولتي_أساس_تيلير_فاكتوري_معلومات": "titiler.core.factory.MultiBaseTilerFactory.info",
    "تيتيلير_كور_فاليداتيون_ريكوير_جيوجسون_جيوميتريس": "titiler.core.validation.require_geojson_geometries",
    "تيتيلير_كور_فاليداتيون_سيباراتيد_بارسيبل_فلوتس_ريجيكس": "titiler.core.validation.separated_parseable_floats_regex",
    "تيتيلير_كور_فاليداتيون_فاليدات_بوكس": "titiler.core.validation.validate_bbox",
    "تيتيلير_كور_فاليداتيون_فاليدات_جسون": "titiler.core.validation.validate_json",
    "تيتيلير_كور_فاليداتيون_فاليدات_ريسكال": "titiler.core.validation.validate_rescale",
    "تيتيلير_كور_فاليداتيون_فاليدات_كرس": "titiler.core.validation.validate_crs",
    "تيتيلير_كور_فاليداتيون_فاليدات_كولور_فورمولا": "titiler.core.validation.validate_color_formula",
    "تيتيلير_كور_موديلس_OGC_باوندينج_بوكس": "titiler.core.models.OGC.BoundingBox",
    "تيتيلير_كور_موديلس_OGC_بروبيرتيس": "titiler.core.models.OGC.Properties",
    "تيتيلير_كور_موديلس_OGC_بروبيرتيس_ستشيما": "titiler.core.models.OGC.PropertiesSchema",
    "تيتيلير_كور_موديلس_OGC_تيل_بوينت": "titiler.core.models.OGC.TilePoint",
    "تيتيلير_كور_موديلس_OGC_تيل_ضبط": "titiler.core.models.OGC.TileSet",
    "تيتيلير_كور_موديلس_OGC_تيل_ضبط_قائمة": "titiler.core.models.OGC.TileSetList",
    "تيتيلير_كور_موديلس_OGC_تيل_ماتريكس_ضبط_ريف": "titiler.core.models.OGC.TileMatrixSetRef",
    "تيتيلير_كور_موديلس_OGC_تيل_ماتريكس_ضبط_قائمة": "titiler.core.models.OGC.TileMatrixSetList",
    "تيتيلير_كور_موديلس_OGC_تيل_ماتريكس_ليميتس": "titiler.core.models.OGC.TileMatrixLimits",
    "تيتيلير_كور_موديلس_OGC_جيوسباتيال_بيانات": "titiler.core.models.OGC.GeospatialData",
    "تيتيلير_كور_موديلس_OGC_ستيل": "titiler.core.models.OGC.Style",
    "تيتيلير_كور_موديلس_OGC_كونفورمانك": "titiler.core.models.OGC.Conformance",
    "تيتيلير_كور_موديلس_OGC_لاندينج": "titiler.core.models.OGC.Landing",
    "تيتيلير_كور_موديلس_OGC_وقت_ستامب": "titiler.core.models.OGC.TimeStamp",
    "تيتيلير_كور_موديلس_ريسبونسيس_إحصاءات_ين_جيو_JSON": "titiler.core.models.responses.StatisticsInGeoJSON",
    "تيتيلير_كور_موديلس_ريسبونسيس_بوينت": "titiler.core.models.responses.Point",
    "تيتيلير_كور_موديلس_ريسبونسيس_فيتور_اتحاد_بوليجون_مولتي_بوليجون_قاموس_نص_معلومات": "titiler.core.models.responses.Feature[Union[Polygon, MultiPolygon], dict[str, Info]]",
    "تيتيلير_كور_موديلس_ريسبونسيس_فيتور_اتحاد_بوليجون_مولتي_بوليجون_معلومات": "titiler.core.models.responses.Feature[Union[Polygon, MultiPolygon], Info]",
    "تيتيلير_كور_موديلس_ريسبونسيس_فيتور_انوتاتيد_اتحاد_بوينت_مولتي_بوينت_سطر_نص_مولتي_سطر_نص_بوليجون_مولتي_بوليجون_جيوميتري_كوليكتيون_فيلد_معلومات_انوتاتيون_لاشيء_نوع_ريكويريد_صحيح_ديسكريميناتور_نوع_إحصاءات_ين_جيو_JSON": "titiler.core.models.responses.Feature[Annotated[Union[Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon, GeometryCollection], FieldInfo(annotation=NoneType, required=True, discriminator='type')], StatisticsInGeoJSON]",
    "تيتيلير_كور_موديلس_ريسبونسيس_فيتور_كوليكتيون_فيتور_انوتاتيد_اتحاد_بوينت_مولتي_بوينت_سطر_نص_مولتي_سطر_نص_بوليجون_مولتي_بوليجون_جيوميتري_كوليكتيون_فيلد_معلومات_انوتاتيون_لاشيء_نوع_ريكويريد_صحيح_ديسكريميناتور_نوع_إحصاءات_ين_جيو_JSON": "titiler.core.models.responses.FeatureCollection[Feature[Annotated[Union[Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon, GeometryCollection], FieldInfo(annotation=NoneType, required=True, discriminator='type')], StatisticsInGeoJSON]]",
    "تيتيلير_كور_موديلس_ريسبونسيس_كولور_طبّق_ريف": "titiler.core.models.responses.ColorMapRef",
    "تيتيلير_كور_موديلس_ريسبونسيس_كولور_طبّق_قائمة": "titiler.core.models.responses.ColorMapList",
    "تيتيلير_كور_موديلس_كومون_لينك": "titiler.core.models.common.Link",
    "تيتيلير_كور_موديلس_مابوكس_تي_تيلير_JSON": "titiler.core.models.mapbox.TiTilerJSON",
    "تيتيلير_كور_موديلس_مابوكس_تيل_JSON": "titiler.core.models.mapbox.TileJSON",
    "تيتيلير_كور_موديلس_مابوكس_تيل_JSON_كومبوت_سينتير": "titiler.core.models.mapbox.TileJSON.compute_center",
    "تيتيلير_كور_موديلس_مابوكس_لير_JSON": "titiler.core.models.mapbox.LayerJSON",
    "تيتيلير_كور_ميدليوار_JSON_فورماتير": "titiler.core.middleware.JSONFormatter",
    "تيتيلير_كور_ميدليوار_JSON_فورماتير_فورمات": "titiler.core.middleware.JSONFormatter.format",
    "تيتيلير_كور_ميدليوار_JSON_فورماتير_كونفيرتير": "titiler.core.middleware.JSONFormatter.converter",
    "تيتيلير_كور_ميدليوار_إجمالي_وقت_ميدليوار": "titiler.core.middleware.TotalTimeMiddleware",
    "تيتيلير_كور_ميدليوار_ذاكرة_مؤقتة_كونترول_ميدليوار": "titiler.core.middleware.CacheControlMiddleware",
    "تيتيلير_كور_ميدليوار_لوجير_ميدليوار": "titiler.core.middleware.LoggerMiddleware",
    "تيتيلير_كور_ميدليوار_لوير_كاس_كويري_نص_ميدليوار": "titiler.core.middleware.LowerCaseQueryStringMiddleware",
    "تيتيلير_كور_وتيلس_TMS_ليميتس": "titiler.core.utils.TMSLimits",
    "تيتيلير_كور_وتيلس_إنشاء_هتمل_ريسبونس": "titiler.core.utils.create_html_response",
    "تيتيلير_كور_وتيلس_اكسيبت_ميديا_نوع": "titiler.core.utils.accept_media_type",
    "تيتيلير_كور_وتيلس_باوندس_إلى_جيوميتري": "titiler.core.utils.bounds_to_geometry",
    "تيتيلير_كور_وتيلس_تشيك_كويري_بارامس": "titiler.core.utils.check_query_params",
    "تيتيلير_كور_وتيلس_تمس_إلى_كسمل": "titiler.core.utils.tms_to_xml",
    "تيتيلير_كور_وتيلس_تمس_ليميتس": "titiler.core.utils.tms_limits",
    "تيتيلير_كور_وتيلس_تمس_ليميتس_إلى_كسمل": "titiler.core.utils.tms_limits_to_xml",
    "تيتيلير_كور_وتيلس_جلب_ديبيندينسي_كويري_بارامس": "titiler.core.utils.get_dependency_query_params",
    "تيتيلير_كور_وتيلس_حدّث_وبينابي": "titiler.core.utils.update_openapi",
    "تيتيلير_كور_وتيلس_ديبيندينسيس_إلى_وبينابي_بارامس": "titiler.core.utils.dependencies_to_openapi_params",
    "تيتيلير_كور_وتيلس_ديسيرياليز_كويري_بارامس": "titiler.core.utils.deserialize_query_params",
    "تيتيلير_كور_وتيلس_ريسكال_اري": "titiler.core.utils.rescale_array",
    "تيتيلير_كور_وتيلس_ريندير_يماج": "titiler.core.utils.render_image",
    "تيتيلير_كور_وتيلس_ريو_كرس_إلى_بيبروج": "titiler.core.utils.rio_crs_to_pyproj",
    "تيتيلير_كور_وتيلس_يكستراكت_كويري_بارامس": "titiler.core.utils.extract_query_params",
    "تيتيلير_كور_يرورس_أضف_استثناء_هاندليرس": "titiler.core.errors.add_exception_handlers",
    "تيتيلير_كور_يرورس_استثناء_هاندلير_فاكتوري": "titiler.core.errors.exception_handler_factory",
    "تيتيلير_كور_يرورس_باد_ريكويست_خطأ": "titiler.core.errors.BadRequestError",
    "تيتيلير_كور_يرورس_تيل_نوت_فاوند_خطأ": "titiler.core.errors.TileNotFoundError",
    "تيتيلير_كور_يرورس_تيلير_خطأ": "titiler.core.errors.TilerError",
}

TITILER_CORE_CONSTS = {
}

IMPORT_MODULES = ['titiler', 'titiler.core.algorithm', 'titiler.core.algorithm.base', 'titiler.core.algorithm.dem', 'titiler.core.algorithm.image', 'titiler.core.algorithm.index', 'titiler.core.algorithm.ops', 'titiler.core.dependencies', 'titiler.core.errors', 'titiler.core.factory', 'titiler.core.middleware', 'titiler.core.models.OGC', 'titiler.core.models.common', 'titiler.core.models.mapbox', 'titiler.core.models.responses', 'titiler.core.resources.enums', 'titiler.core.resources.responses', 'titiler.core.routing', 'titiler.core.telemetry', 'titiler.core.utils', 'titiler.core.validation']
IMPORT_CHECK = r"(?<![\w.])(?:titiler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TITILER_CORE_HELP = [
    "# titiler_core - مكتبة titiler للغة APL",
]

_TITILER_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _titiler_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TITILER_CORE_CONSTS:
        return TITILER_CORE_CONSTS[word]
    if word in TITILER_CORE_FUNCS:
        return TITILER_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TITILER_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TITILER_CORE_TOKEN.sub(_titiler_core_replace, text)
