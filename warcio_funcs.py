"""مولّد تلقائياً — مكتبة warcio لـ APL.

مكتبة warcio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية warcio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WARCIO_FUNCS = {
    "وارسيو_ارتشيفيتيراتور_ARC_مكرر": "warcio.archiveiterator.ARCIterator",
    "وارسيو_ارتشيفيتيراتور_WARC_مكرر": "warcio.archiveiterator.WARCIterator",
    "وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر": "warcio.archiveiterator.ArchiveIterator",
    "وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_أغلق": "warcio.archiveiterator.ArchiveIterator.close",
    "وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_اقرأ_إلى_نهاية": "warcio.archiveiterator.ArchiveIterator.read_to_end",
    "وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_جلب_ريكورد_طول": "warcio.archiveiterator.ArchiveIterator.get_record_length",
    "وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_جلب_ريكورد_وفسيت": "warcio.archiveiterator.ArchiveIterator.get_record_offset",
    "وارسيو_ارتشيفيتيراتور_ونسيكابل_يت_تيلابل": "warcio.archiveiterator.UnseekableYetTellable",
    "وارسيو_ارتشيفيتيراتور_ونسيكابل_يت_تيلابل_اقرأ": "warcio.archiveiterator.UnseekableYetTellable.read",
    "وارسيو_ارتشيفيتيراتور_ونسيكابل_يت_تيلابل_تيل": "warcio.archiveiterator.UnseekableYetTellable.tell",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير": "warcio.bufferedreaders.BufferedReader",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_أغلق": "warcio.bufferedreaders.BufferedReader.close",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_أغلق_ديكومبريسور": "warcio.bufferedreaders.BufferedReader.close_decompressor",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_اقرأ": "warcio.bufferedreaders.BufferedReader.read",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_اقرأ_التالي_ميمبير": "warcio.bufferedreaders.BufferedReader.read_next_member",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_تيل": "warcio.bufferedreaders.BufferedReader.tell",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_جلب_سوبورتيد_ديكومبريسورس": "warcio.bufferedreaders.BufferedReader.get_supported_decompressors",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_ريدلين": "warcio.bufferedreaders.BufferedReader.readline",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_ريم_طول": "warcio.bufferedreaders.BufferedReader.rem_length",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_ضبط_ديكومب": "warcio.bufferedreaders.BufferedReader.set_decomp",
    "وارسيو_بوفيريدريديرس_بوفيريد_ريدير_يمبتي": "warcio.bufferedreaders.BufferedReader.empty",
    "وارسيو_بوفيريدريديرس_تري_بروتلي_ينيت": "warcio.bufferedreaders.try_brotli_init",
    "وارسيو_بوفيريدريديرس_جزيب_ديكومبريسور": "warcio.bufferedreaders.gzip_decompressor",
    "وارسيو_بوفيريدريديرس_ديفلات_ديكومبريسور": "warcio.bufferedreaders.deflate_decompressor",
    "وارسيو_بوفيريدريديرس_ديفلات_ديكومبريسور_الت": "warcio.bufferedreaders.deflate_decompressor_alt",
    "وارسيو_بوفيريدريديرس_ديكومبريسينج_بوفيريد_ريدير": "warcio.bufferedreaders.DecompressingBufferedReader",
    "وارسيو_بوفيريدريديرس_مقطّع_بيانات_استثناء": "warcio.bufferedreaders.ChunkedDataException",
    "وارسيو_بوفيريدريديرس_مقطّع_بيانات_ريدير": "warcio.bufferedreaders.ChunkedDataReader",
    "وارسيو_تشيكير_تشيكير": "warcio.checker.Checker",
    "وارسيو_تشيكير_تشيكير_بروسيس_كل": "warcio.checker.Checker.process_all",
    "وارسيو_تشيكير_تشيكير_بروسيس_واحد": "warcio.checker.Checker.process_one",
    "وارسيو_تيميوتيلس_تاريخ_ووقت_إلى_تيميستامب": "warcio.timeutils.datetime_to_timestamp",
    "وارسيو_تيميوتيلس_تاريخ_ووقت_إلى_هتب_تاريخ": "warcio.timeutils.datetime_to_http_date",
    "وارسيو_تيميوتيلس_تاريخ_ووقت_إلى_يسو_تاريخ": "warcio.timeutils.datetime_to_iso_date",
    "وارسيو_تيميوتيلس_تيميستامب_20_نو": "warcio.timeutils.timestamp20_now",
    "وارسيو_تيميوتيلس_تيميستامب_إلى_تاريخ_ووقت": "warcio.timeutils.timestamp_to_datetime",
    "وارسيو_تيميوتيلس_تيميستامب_إلى_سيك": "warcio.timeutils.timestamp_to_sec",
    "وارسيو_تيميوتيلس_تيميستامب_إلى_هتب_تاريخ": "warcio.timeutils.timestamp_to_http_date",
    "وارسيو_تيميوتيلس_تيميستامب_إلى_يسو_تاريخ": "warcio.timeutils.timestamp_to_iso_date",
    "وارسيو_تيميوتيلس_تيميستامب_نو": "warcio.timeutils.timestamp_now",
    "وارسيو_تيميوتيلس_حشو_تيميستامب": "warcio.timeutils.pad_timestamp",
    "وارسيو_تيميوتيلس_سيك_إلى_تيميستامب": "warcio.timeutils.sec_to_timestamp",
    "وارسيو_تيميوتيلس_هتب_تاريخ_إلى_تاريخ_ووقت": "warcio.timeutils.http_date_to_datetime",
    "وارسيو_تيميوتيلس_هتب_تاريخ_إلى_تيميستامب": "warcio.timeutils.http_date_to_timestamp",
    "وارسيو_تيميوتيلس_يسو_تاريخ_إلى_تاريخ_ووقت": "warcio.timeutils.iso_date_to_datetime",
    "وارسيو_تيميوتيلس_يسو_تاريخ_إلى_تيميستامب": "warcio.timeutils.iso_date_to_timestamp",
    "وارسيو_ديجيستفيريفينجريدير_ديجيست_تشيكير": "warcio.digestverifyingreader.DigestChecker",
    "وارسيو_ديجيستفيريفينجريدير_ديجيست_تشيكير_بروبليم": "warcio.digestverifyingreader.DigestChecker.problem",
    "وارسيو_ديجيستفيريفينجريدير_ديجيست_فيريفينج_ريدير": "warcio.digestverifyingreader.DigestVerifyingReader",
    "وارسيو_ديجيستفيريفينجريدير_ديجيست_فيريفينج_ريدير_بداية_بيلود": "warcio.digestverifyingreader.DigestVerifyingReader.begin_payload",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير": "warcio.recordbuilder.RecordBuilder",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_إنشاء_ريفيسيت_ريكورد": "warcio.recordbuilder.RecordBuilder.create_revisit_record",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_إنشاء_وارسينفو_ريكورد": "warcio.recordbuilder.RecordBuilder.create_warcinfo_record",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_إنشاء_وارك_ريكورد": "warcio.recordbuilder.RecordBuilder.create_warc_record",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_كور_وارك_تاريخ": "warcio.recordbuilder.RecordBuilder.curr_warc_date",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_ينسور_ديجيست": "warcio.recordbuilder.RecordBuilder.ensure_digest",
    "وارسيو_ريكوردلودير_ARC_2_WARC_هيديرس_بارسير": "warcio.recordloader.ARC2WARCHeadersParser",
    "وارسيو_ريكوردلودير_ARC_2_WARC_هيديرس_بارسير_جلب_ريك_نوع": "warcio.recordloader.ARC2WARCHeadersParser.get_rec_type",
    "وارسيو_ريكوردلودير_ARC_2_WARC_هيديرس_بارسير_جلب_هيدير_ناميس": "warcio.recordloader.ARC2WARCHeadersParser.get_header_names",
    "وارسيو_ريكوردلودير_ARC_هيديرس_بارسير": "warcio.recordloader.ARCHeadersParser",
    "وارسيو_ريكوردلودير_ARC_هيديرس_بارسير_بارس": "warcio.recordloader.ARCHeadersParser.parse",
    "وارسيو_ريكوردلودير_ARC_هيديرس_بارسير_جلب_ريك_نوع": "warcio.recordloader.ARCHeadersParser.get_rec_type",
    "وارسيو_ريكوردلودير_ARC_هيديرس_بارسير_جلب_هيدير_ناميس": "warcio.recordloader.ARCHeadersParser.get_header_names",
    "وارسيو_ريكوردلودير_ارك_وارك_ريكورد": "warcio.recordloader.ArcWarcRecord",
    "وارسيو_ريكوردلودير_ارك_وارك_ريكورد_كونتينت_تدفق": "warcio.recordloader.ArcWarcRecord.content_stream",
    "وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير": "warcio.recordloader.ArcWarcRecordLoader",
    "وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير_افتراضي_هتب_هيديرس": "warcio.recordloader.ArcWarcRecordLoader.default_http_headers",
    "وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير_بارس_ريكورد_تدفق": "warcio.recordloader.ArcWarcRecordLoader.parse_record_stream",
    "وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير_حمّل_هتب_هيديرس": "warcio.recordloader.ArcWarcRecordLoader.load_http_headers",
    "وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير_وراب_ديجيست_فيريفينج_تدفق": "warcio.recordloader.ArcWarcRecordLoader.wrap_digest_verifying_stream",
    "وارسيو_ريكومبريسور_ريكومبريسور": "warcio.recompressor.Recompressor",
    "وارسيو_ريكومبريسور_ريكومبريسور_حمّل_اند_اكتب": "warcio.recompressor.Recompressor.load_and_write",
    "وارسيو_ريكومبريسور_ريكومبريسور_ديكومبريس_اند_ريكومبريس": "warcio.recompressor.Recompressor.decompress_and_recompress",
    "وارسيو_ريكومبريسور_ريكومبريسور_ريكومبريس": "warcio.recompressor.Recompressor.recompress",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس": "warcio.statusandheaders.StatusAndHeaders",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_أضف_مدى": "warcio.statusandheaders.StatusAndHeaders.add_range",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_أضف_هيدير": "warcio.statusandheaders.StatusAndHeaders.add_header",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_إلى_اسي_بايتات": "warcio.statusandheaders.StatusAndHeaders.to_ascii_bytes",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_إلى_بايتات": "warcio.statusandheaders.StatusAndHeaders.to_bytes",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_إلى_نص": "warcio.statusandheaders.StatusAndHeaders.to_str",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_احذف_هيدير": "warcio.statusandheaders.StatusAndHeaders.remove_header",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير": "warcio.statusandheaders.StatusAndHeadersParser",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_استثناء": "warcio.statusandheaders.StatusAndHeadersParserException",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_بارس": "warcio.statusandheaders.StatusAndHeadersParser.parse",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_ديكود_هيدير": "warcio.statusandheaders.StatusAndHeadersParser.decode_header",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_قسّم_بريفيكس": "warcio.statusandheaders.StatusAndHeadersParser.split_prefix",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_ماك_وارك_يد": "warcio.statusandheaders.StatusAndHeadersParser.make_warc_id",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بيرسينت_ينكود_نون_اسي_هيديرس": "warcio.statusandheaders.StatusAndHeaders.percent_encode_non_ascii_headers",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_جلب": "warcio.statusandheaders.StatusAndHeaders.get",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_جلب_ستاتوسكود": "warcio.statusandheaders.StatusAndHeaders.get_statuscode",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_جلب_هيدير": "warcio.statusandheaders.StatusAndHeaders.get_header",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_ريبلاك_هيدير": "warcio.statusandheaders.StatusAndHeaders.replace_header",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_فاليدات_ستاتوسلين": "warcio.statusandheaders.StatusAndHeaders.validate_statusline",
    "وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_كومبوت_هيديرس_بوفير": "warcio.statusandheaders.StatusAndHeaders.compute_headers_buffer",
    "وارسيو_كابتور_هتب_ريكوردينج_HTTP_ريسبونس": "warcio.capture_http.RecordingHTTPResponse",
    "وارسيو_كابتور_هتب_ريكوردينج_HTTP_كونيكتيون": "warcio.capture_http.RecordingHTTPConnection",
    "وارسيو_كابتور_هتب_ريكوردينج_HTTP_كونيكتيون_بوتريكويست": "warcio.capture_http.RecordingHTTPConnection.putrequest",
    "وارسيو_كابتور_هتب_ريكوردينج_HTTP_كونيكتيون_سيند": "warcio.capture_http.RecordingHTTPConnection.send",
    "وارسيو_كابتور_هتب_ريكوردينج_تدفق": "warcio.capture_http.RecordingStream",
    "وارسيو_كابتور_هتب_ريكوردينج_تدفق_أغلق": "warcio.capture_http.RecordingStream.close",
    "وارسيو_كابتور_هتب_ريكوردينج_تدفق_اقرأ": "warcio.capture_http.RecordingStream.read",
    "وارسيو_كابتور_هتب_ريكوردينج_تدفق_ريدلين": "warcio.capture_http.RecordingStream.readline",
    "وارسيو_كابتور_هتب_ريكوردينج_تدفق_ريدينتو": "warcio.capture_http.RecordingStream.readinto",
    "وارسيو_كابتور_هتب_ريكوردينج_تدفق_فلوش": "warcio.capture_http.RecordingStream.flush",
    "وارسيو_كابتور_هتب_ريكويست_ريكوردير": "warcio.capture_http.RequestRecorder",
    "وارسيو_كابتور_هتب_ريكويست_ريكوردير_اكتب_ريسبونس": "warcio.capture_http.RequestRecorder.write_response",
    "وارسيو_كابتور_هتب_ريكويست_ريكوردير_اكتب_ريكويست": "warcio.capture_http.RequestRecorder.write_request",
    "وارسيو_كابتور_هتب_ريكويست_ريكوردير_بدء": "warcio.capture_http.RequestRecorder.start",
    "وارسيو_كابتور_هتب_ريكويست_ريكوردير_بدء_تونيل": "warcio.capture_http.RequestRecorder.start_tunnel",
    "وارسيو_كابتور_هتب_ريكويست_ريكوردير_دون": "warcio.capture_http.RequestRecorder.done",
    "وارسيو_كابتور_هتب_ريكويست_ريكوردير_ضبط_ريموت_يب": "warcio.capture_http.RequestRecorder.set_remote_ip",
    "وارسيو_كابتور_هتب_ريكويست_ريكوردير_يكستراكت_ورل": "warcio.capture_http.RequestRecorder.extract_url",
    "وارسيو_كابتور_هتب_كابتور_هتب": "warcio.capture_http.capture_http",
    "وارسيو_كلي_تشيكير": "warcio.cli.checker",
    "وارسيو_كلي_جلب_فيرسيون": "warcio.cli.get_version",
    "وارسيو_كلي_ريكومبريسور": "warcio.cli.recompressor",
    "وارسيو_كلي_مين": "warcio.cli.main",
    "وارسيو_كلي_يكستراكتور": "warcio.cli.extractor",
    "وارسيو_كلي_ينديكسير": "warcio.cli.indexer",
    "وارسيو_ليميتريدير_حد_ريدير": "warcio.limitreader.LimitReader",
    "وارسيو_ليميتريدير_حد_ريدير_أغلق": "warcio.limitreader.LimitReader.close",
    "وارسيو_ليميتريدير_حد_ريدير_اقرأ": "warcio.limitreader.LimitReader.read",
    "وارسيو_ليميتريدير_حد_ريدير_تيل": "warcio.limitreader.LimitReader.tell",
    "وارسيو_ليميتريدير_حد_ريدير_ريدلين": "warcio.limitreader.LimitReader.readline",
    "وارسيو_ليميتريدير_حد_ريدير_وراب_تدفق": "warcio.limitreader.LimitReader.wrap_stream",
    "وارسيو_واركوريتير_WARC_وريتير": "warcio.warcwriter.WARCWriter",
    "وارسيو_واركوريتير_WARC_وريتير_اكتب_ريكورد": "warcio.warcwriter.WARCWriter.write_record",
    "وارسيو_واركوريتير_أساس_WARC_وريتير": "warcio.warcwriter.BaseWARCWriter",
    "وارسيو_واركوريتير_أساس_WARC_وريتير_اكتب_ريكورد": "warcio.warcwriter.BaseWARCWriter.write_record",
    "وارسيو_واركوريتير_أساس_WARC_وريتير_اكتب_ريكويست_ريسبونس_زوج": "warcio.warcwriter.BaseWARCWriter.write_request_response_pair",
    "وارسيو_واركوريتير_بوفير_WARC_وريتير": "warcio.warcwriter.BufferWARCWriter",
    "وارسيو_واركوريتير_بوفير_WARC_وريتير_جلب_تدفق": "warcio.warcwriter.BufferWARCWriter.get_stream",
    "وارسيو_واركوريتير_بوفير_WARC_وريتير_جلب_كونتينتس": "warcio.warcwriter.BufferWARCWriter.get_contents",
    "وارسيو_واركوريتير_جزيبينج_غلاف": "warcio.warcwriter.GzippingWrapper",
    "وارسيو_واركوريتير_جزيبينج_غلاف_اكتب": "warcio.warcwriter.GzippingWrapper.write",
    "وارسيو_واركوريتير_جزيبينج_غلاف_فلوش": "warcio.warcwriter.GzippingWrapper.flush",
    "وارسيو_وتيلس_إلى_ناتيف_نص": "warcio.utils.to_native_str",
    "وارسيو_وتيلس_افتح": "warcio.utils.open",
    "وارسيو_وتيلس_افتح_ور_افتراضي": "warcio.utils.open_or_default",
    "وارسيو_وتيلس_ديجيستير": "warcio.utils.Digester",
    "وارسيو_وتيلس_ديجيستير_حدّث": "warcio.utils.Digester.update",
    "وارسيو_وتيلس_فسبيك_افتح": "warcio.utils.fsspec_open",
    "وارسيو_وتيلس_هيديرس_إلى_نص_هيديرس": "warcio.utils.headers_to_str_headers",
    "وارسيو_يكستراكتور_يكستراكتور": "warcio.extractor.Extractor",
    "وارسيو_يكستراكتور_يكستراكتور_يكستراكت": "warcio.extractor.Extractor.extract",
    "وارسيو_يكسيبتيونس_ارتشيف_حمّل_فيليد": "warcio.exceptions.ArchiveLoadFailed",
    "وارسيو_ينديكسير_ينديكسير": "warcio.indexer.Indexer",
    "وارسيو_ينديكسير_ينديكسير_بروسيس_فهرس_ينتري": "warcio.indexer.Indexer.process_index_entry",
    "وارسيو_ينديكسير_ينديكسير_بروسيس_كل": "warcio.indexer.Indexer.process_all",
    "وارسيو_ينديكسير_ينديكسير_بروسيس_واحد": "warcio.indexer.Indexer.process_one",
    "وارسيو_ينديكسير_ينديكسير_جلب_فيلد": "warcio.indexer.Indexer.get_field",
}

WARCIO_CONSTS = {
    "وارسيو_ارتشيفيتيراتور_BUFF_SIZE": "warcio.archiveiterator.BUFF_SIZE",
    "وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_GZIP_ERR_MSG": "warcio.archiveiterator.ArchiveIterator.GZIP_ERR_MSG",
    "وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_INC_ريكورد": "warcio.archiveiterator.ArchiveIterator.INC_RECORD",
    "وارسيو_بوفيريدريديرس_BUFF_SIZE": "warcio.bufferedreaders.BUFF_SIZE",
    "وارسيو_تيميوتيلس_ISO_DT": "warcio.timeutils.ISO_DT",
    "وارسيو_تيميوتيلس_PAD_14_DOWN": "warcio.timeutils.PAD_14_DOWN",
    "وارسيو_تيميوتيلس_PAD_14_UP": "warcio.timeutils.PAD_14_UP",
    "وارسيو_تيميوتيلس_PAD_6_UP": "warcio.timeutils.PAD_6_UP",
    "وارسيو_تيميوتيلس_PAD_MICRO": "warcio.timeutils.PAD_MICRO",
    "وارسيو_تيميوتيلس_تيميستامب_14": "warcio.timeutils.TIMESTAMP_14",
    "وارسيو_ريكوردبويلدير_BUFF_SIZE": "warcio.recordbuilder.BUFF_SIZE",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_WARC_1_0": "warcio.recordbuilder.RecordBuilder.WARC_1_0",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_WARC_1_1": "warcio.recordbuilder.RecordBuilder.WARC_1_1",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_WARC_فيرسيون": "warcio.recordbuilder.RecordBuilder.WARC_VERSION",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_ريفيسيت_بروفيل": "warcio.recordbuilder.RecordBuilder.REVISIT_PROFILE",
    "وارسيو_ريكوردبويلدير_ريكورد_بويلدير_ريفيسيت_بروفيل_1_1": "warcio.recordbuilder.RecordBuilder.REVISIT_PROFILE_1_1",
    "وارسيو_كابتور_هتب_BUFF_SIZE": "warcio.capture_http.BUFF_SIZE",
    "وارسيو_وتيلس_BUFF_SIZE": "warcio.utils.BUFF_SIZE",
    "وارسيو_وتيلس_HAS_فسبيك": "warcio.utils.HAS_FSSPEC",
    "وارسيو_يكستراكتور_BUFF_SIZE": "warcio.extractor.BUFF_SIZE",
    "وارسيو_يكستراكتور_يكستراكتور_READ_SIZE": "warcio.extractor.Extractor.READ_SIZE",
}

IMPORT_MODULES = ['warcio', 'warcio.archiveiterator', 'warcio.bufferedreaders', 'warcio.capture_http', 'warcio.checker', 'warcio.cli', 'warcio.digestverifyingreader', 'warcio.exceptions', 'warcio.extractor', 'warcio.indexer', 'warcio.limitreader', 'warcio.recompressor', 'warcio.recordbuilder', 'warcio.recordloader', 'warcio.statusandheaders', 'warcio.timeutils', 'warcio.utils', 'warcio.warcwriter']
IMPORT_CHECK = r"(?<![\w.])(?:warcio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WARCIO_HELP = [
    "# warcio - مكتبة warcio للغة APL",
]

_WARCIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _warcio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WARCIO_CONSTS:
        return WARCIO_CONSTS[word]
    if word in WARCIO_FUNCS:
        return WARCIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WARCIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WARCIO_TOKEN.sub(_warcio_replace, text)
