Last updated: 2026-12-04

# مكتبة warcio للغة APL

مكتبة warcio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `warcio`.

## التثبيت

```
عمار مكتبة تحميل warcio
```

أو من داخل مشروعك:

```apl
استورد warcio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `warcio`، فلازم تكون متسطبة:

```
pip install warcio
```

## الكلمات اللي بتضيفها

**172 عنصراً عربياً** (الدوال: 151، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وارسيو_ارتشيفيتيراتور_ARC_مكرر` | `warcio.archiveiterator.ARCIterator` | دالة |
| `وارسيو_ارتشيفيتيراتور_WARC_مكرر` | `warcio.archiveiterator.WARCIterator` | دالة |
| `وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر` | `warcio.archiveiterator.ArchiveIterator` | دالة |
| `وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_أغلق` | `warcio.archiveiterator.ArchiveIterator.close` | دالة |
| `وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_اقرأ_إلى_نهاية` | `warcio.archiveiterator.ArchiveIterator.read_to_end` | دالة |
| `وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_جلب_ريكورد_طول` | `warcio.archiveiterator.ArchiveIterator.get_record_length` | دالة |
| `وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_جلب_ريكورد_وفسيت` | `warcio.archiveiterator.ArchiveIterator.get_record_offset` | دالة |
| `وارسيو_ارتشيفيتيراتور_ونسيكابل_يت_تيلابل` | `warcio.archiveiterator.UnseekableYetTellable` | دالة |
| `وارسيو_ارتشيفيتيراتور_ونسيكابل_يت_تيلابل_اقرأ` | `warcio.archiveiterator.UnseekableYetTellable.read` | دالة |
| `وارسيو_ارتشيفيتيراتور_ونسيكابل_يت_تيلابل_تيل` | `warcio.archiveiterator.UnseekableYetTellable.tell` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير` | `warcio.bufferedreaders.BufferedReader` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_أغلق` | `warcio.bufferedreaders.BufferedReader.close` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_أغلق_ديكومبريسور` | `warcio.bufferedreaders.BufferedReader.close_decompressor` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_اقرأ` | `warcio.bufferedreaders.BufferedReader.read` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_اقرأ_التالي_ميمبير` | `warcio.bufferedreaders.BufferedReader.read_next_member` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_تيل` | `warcio.bufferedreaders.BufferedReader.tell` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_جلب_سوبورتيد_ديكومبريسورس` | `warcio.bufferedreaders.BufferedReader.get_supported_decompressors` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_ريدلين` | `warcio.bufferedreaders.BufferedReader.readline` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_ريم_طول` | `warcio.bufferedreaders.BufferedReader.rem_length` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_ضبط_ديكومب` | `warcio.bufferedreaders.BufferedReader.set_decomp` | دالة |
| `وارسيو_بوفيريدريديرس_بوفيريد_ريدير_يمبتي` | `warcio.bufferedreaders.BufferedReader.empty` | دالة |
| `وارسيو_بوفيريدريديرس_تري_بروتلي_ينيت` | `warcio.bufferedreaders.try_brotli_init` | دالة |
| `وارسيو_بوفيريدريديرس_جزيب_ديكومبريسور` | `warcio.bufferedreaders.gzip_decompressor` | دالة |
| `وارسيو_بوفيريدريديرس_ديفلات_ديكومبريسور` | `warcio.bufferedreaders.deflate_decompressor` | دالة |
| `وارسيو_بوفيريدريديرس_ديفلات_ديكومبريسور_الت` | `warcio.bufferedreaders.deflate_decompressor_alt` | دالة |
| `وارسيو_بوفيريدريديرس_ديكومبريسينج_بوفيريد_ريدير` | `warcio.bufferedreaders.DecompressingBufferedReader` | دالة |
| `وارسيو_بوفيريدريديرس_مقطّع_بيانات_استثناء` | `warcio.bufferedreaders.ChunkedDataException` | دالة |
| `وارسيو_بوفيريدريديرس_مقطّع_بيانات_ريدير` | `warcio.bufferedreaders.ChunkedDataReader` | دالة |
| `وارسيو_تشيكير_تشيكير` | `warcio.checker.Checker` | دالة |
| `وارسيو_تشيكير_تشيكير_بروسيس_كل` | `warcio.checker.Checker.process_all` | دالة |
| `وارسيو_تشيكير_تشيكير_بروسيس_واحد` | `warcio.checker.Checker.process_one` | دالة |
| `وارسيو_تيميوتيلس_تاريخ_ووقت_إلى_تيميستامب` | `warcio.timeutils.datetime_to_timestamp` | دالة |
| `وارسيو_تيميوتيلس_تاريخ_ووقت_إلى_هتب_تاريخ` | `warcio.timeutils.datetime_to_http_date` | دالة |
| `وارسيو_تيميوتيلس_تاريخ_ووقت_إلى_يسو_تاريخ` | `warcio.timeutils.datetime_to_iso_date` | دالة |
| `وارسيو_تيميوتيلس_تيميستامب_20_نو` | `warcio.timeutils.timestamp20_now` | دالة |
| `وارسيو_تيميوتيلس_تيميستامب_إلى_تاريخ_ووقت` | `warcio.timeutils.timestamp_to_datetime` | دالة |
| `وارسيو_تيميوتيلس_تيميستامب_إلى_سيك` | `warcio.timeutils.timestamp_to_sec` | دالة |
| `وارسيو_تيميوتيلس_تيميستامب_إلى_هتب_تاريخ` | `warcio.timeutils.timestamp_to_http_date` | دالة |
| `وارسيو_تيميوتيلس_تيميستامب_إلى_يسو_تاريخ` | `warcio.timeutils.timestamp_to_iso_date` | دالة |
| `وارسيو_تيميوتيلس_تيميستامب_نو` | `warcio.timeutils.timestamp_now` | دالة |
| `وارسيو_تيميوتيلس_حشو_تيميستامب` | `warcio.timeutils.pad_timestamp` | دالة |
| `وارسيو_تيميوتيلس_سيك_إلى_تيميستامب` | `warcio.timeutils.sec_to_timestamp` | دالة |
| `وارسيو_تيميوتيلس_هتب_تاريخ_إلى_تاريخ_ووقت` | `warcio.timeutils.http_date_to_datetime` | دالة |
| `وارسيو_تيميوتيلس_هتب_تاريخ_إلى_تيميستامب` | `warcio.timeutils.http_date_to_timestamp` | دالة |
| `وارسيو_تيميوتيلس_يسو_تاريخ_إلى_تاريخ_ووقت` | `warcio.timeutils.iso_date_to_datetime` | دالة |
| `وارسيو_تيميوتيلس_يسو_تاريخ_إلى_تيميستامب` | `warcio.timeutils.iso_date_to_timestamp` | دالة |
| `وارسيو_ديجيستفيريفينجريدير_ديجيست_تشيكير` | `warcio.digestverifyingreader.DigestChecker` | دالة |
| `وارسيو_ديجيستفيريفينجريدير_ديجيست_تشيكير_بروبليم` | `warcio.digestverifyingreader.DigestChecker.problem` | دالة |
| `وارسيو_ديجيستفيريفينجريدير_ديجيست_فيريفينج_ريدير` | `warcio.digestverifyingreader.DigestVerifyingReader` | دالة |
| `وارسيو_ديجيستفيريفينجريدير_ديجيست_فيريفينج_ريدير_بداية_بيلود` | `warcio.digestverifyingreader.DigestVerifyingReader.begin_payload` | دالة |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير` | `warcio.recordbuilder.RecordBuilder` | دالة |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_إنشاء_ريفيسيت_ريكورد` | `warcio.recordbuilder.RecordBuilder.create_revisit_record` | دالة |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_إنشاء_وارسينفو_ريكورد` | `warcio.recordbuilder.RecordBuilder.create_warcinfo_record` | دالة |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_إنشاء_وارك_ريكورد` | `warcio.recordbuilder.RecordBuilder.create_warc_record` | دالة |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_كور_وارك_تاريخ` | `warcio.recordbuilder.RecordBuilder.curr_warc_date` | دالة |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_ينسور_ديجيست` | `warcio.recordbuilder.RecordBuilder.ensure_digest` | دالة |
| `وارسيو_ريكوردلودير_ARC_2_WARC_هيديرس_بارسير` | `warcio.recordloader.ARC2WARCHeadersParser` | دالة |
| `وارسيو_ريكوردلودير_ARC_2_WARC_هيديرس_بارسير_جلب_ريك_نوع` | `warcio.recordloader.ARC2WARCHeadersParser.get_rec_type` | دالة |
| `وارسيو_ريكوردلودير_ARC_2_WARC_هيديرس_بارسير_جلب_هيدير_ناميس` | `warcio.recordloader.ARC2WARCHeadersParser.get_header_names` | دالة |
| `وارسيو_ريكوردلودير_ARC_هيديرس_بارسير` | `warcio.recordloader.ARCHeadersParser` | دالة |
| `وارسيو_ريكوردلودير_ARC_هيديرس_بارسير_بارس` | `warcio.recordloader.ARCHeadersParser.parse` | دالة |
| `وارسيو_ريكوردلودير_ARC_هيديرس_بارسير_جلب_ريك_نوع` | `warcio.recordloader.ARCHeadersParser.get_rec_type` | دالة |
| `وارسيو_ريكوردلودير_ARC_هيديرس_بارسير_جلب_هيدير_ناميس` | `warcio.recordloader.ARCHeadersParser.get_header_names` | دالة |
| `وارسيو_ريكوردلودير_ارك_وارك_ريكورد` | `warcio.recordloader.ArcWarcRecord` | دالة |
| `وارسيو_ريكوردلودير_ارك_وارك_ريكورد_كونتينت_تدفق` | `warcio.recordloader.ArcWarcRecord.content_stream` | دالة |
| `وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير` | `warcio.recordloader.ArcWarcRecordLoader` | دالة |
| `وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير_افتراضي_هتب_هيديرس` | `warcio.recordloader.ArcWarcRecordLoader.default_http_headers` | دالة |
| `وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير_بارس_ريكورد_تدفق` | `warcio.recordloader.ArcWarcRecordLoader.parse_record_stream` | دالة |
| `وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير_حمّل_هتب_هيديرس` | `warcio.recordloader.ArcWarcRecordLoader.load_http_headers` | دالة |
| `وارسيو_ريكوردلودير_ارك_وارك_ريكورد_لودير_وراب_ديجيست_فيريفينج_تدفق` | `warcio.recordloader.ArcWarcRecordLoader.wrap_digest_verifying_stream` | دالة |
| `وارسيو_ريكومبريسور_ريكومبريسور` | `warcio.recompressor.Recompressor` | دالة |
| `وارسيو_ريكومبريسور_ريكومبريسور_حمّل_اند_اكتب` | `warcio.recompressor.Recompressor.load_and_write` | دالة |
| `وارسيو_ريكومبريسور_ريكومبريسور_ديكومبريس_اند_ريكومبريس` | `warcio.recompressor.Recompressor.decompress_and_recompress` | دالة |
| `وارسيو_ريكومبريسور_ريكومبريسور_ريكومبريس` | `warcio.recompressor.Recompressor.recompress` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس` | `warcio.statusandheaders.StatusAndHeaders` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_أضف_مدى` | `warcio.statusandheaders.StatusAndHeaders.add_range` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_أضف_هيدير` | `warcio.statusandheaders.StatusAndHeaders.add_header` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_إلى_اسي_بايتات` | `warcio.statusandheaders.StatusAndHeaders.to_ascii_bytes` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_إلى_بايتات` | `warcio.statusandheaders.StatusAndHeaders.to_bytes` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_إلى_نص` | `warcio.statusandheaders.StatusAndHeaders.to_str` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_احذف_هيدير` | `warcio.statusandheaders.StatusAndHeaders.remove_header` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير` | `warcio.statusandheaders.StatusAndHeadersParser` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_استثناء` | `warcio.statusandheaders.StatusAndHeadersParserException` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_بارس` | `warcio.statusandheaders.StatusAndHeadersParser.parse` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_ديكود_هيدير` | `warcio.statusandheaders.StatusAndHeadersParser.decode_header` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_قسّم_بريفيكس` | `warcio.statusandheaders.StatusAndHeadersParser.split_prefix` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بارسير_ماك_وارك_يد` | `warcio.statusandheaders.StatusAndHeadersParser.make_warc_id` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_بيرسينت_ينكود_نون_اسي_هيديرس` | `warcio.statusandheaders.StatusAndHeaders.percent_encode_non_ascii_headers` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_جلب` | `warcio.statusandheaders.StatusAndHeaders.get` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_جلب_ستاتوسكود` | `warcio.statusandheaders.StatusAndHeaders.get_statuscode` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_جلب_هيدير` | `warcio.statusandheaders.StatusAndHeaders.get_header` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_ريبلاك_هيدير` | `warcio.statusandheaders.StatusAndHeaders.replace_header` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_فاليدات_ستاتوسلين` | `warcio.statusandheaders.StatusAndHeaders.validate_statusline` | دالة |
| `وارسيو_ستاتوساندهيديرس_ستاتوس_اند_هيديرس_كومبوت_هيديرس_بوفير` | `warcio.statusandheaders.StatusAndHeaders.compute_headers_buffer` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_HTTP_ريسبونس` | `warcio.capture_http.RecordingHTTPResponse` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_HTTP_كونيكتيون` | `warcio.capture_http.RecordingHTTPConnection` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_HTTP_كونيكتيون_بوتريكويست` | `warcio.capture_http.RecordingHTTPConnection.putrequest` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_HTTP_كونيكتيون_سيند` | `warcio.capture_http.RecordingHTTPConnection.send` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_تدفق` | `warcio.capture_http.RecordingStream` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_تدفق_أغلق` | `warcio.capture_http.RecordingStream.close` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_تدفق_اقرأ` | `warcio.capture_http.RecordingStream.read` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_تدفق_ريدلين` | `warcio.capture_http.RecordingStream.readline` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_تدفق_ريدينتو` | `warcio.capture_http.RecordingStream.readinto` | دالة |
| `وارسيو_كابتور_هتب_ريكوردينج_تدفق_فلوش` | `warcio.capture_http.RecordingStream.flush` | دالة |
| `وارسيو_كابتور_هتب_ريكويست_ريكوردير` | `warcio.capture_http.RequestRecorder` | دالة |
| `وارسيو_كابتور_هتب_ريكويست_ريكوردير_اكتب_ريسبونس` | `warcio.capture_http.RequestRecorder.write_response` | دالة |
| `وارسيو_كابتور_هتب_ريكويست_ريكوردير_اكتب_ريكويست` | `warcio.capture_http.RequestRecorder.write_request` | دالة |
| `وارسيو_كابتور_هتب_ريكويست_ريكوردير_بدء` | `warcio.capture_http.RequestRecorder.start` | دالة |
| `وارسيو_كابتور_هتب_ريكويست_ريكوردير_بدء_تونيل` | `warcio.capture_http.RequestRecorder.start_tunnel` | دالة |
| `وارسيو_كابتور_هتب_ريكويست_ريكوردير_دون` | `warcio.capture_http.RequestRecorder.done` | دالة |
| `وارسيو_كابتور_هتب_ريكويست_ريكوردير_ضبط_ريموت_يب` | `warcio.capture_http.RequestRecorder.set_remote_ip` | دالة |
| `وارسيو_كابتور_هتب_ريكويست_ريكوردير_يكستراكت_ورل` | `warcio.capture_http.RequestRecorder.extract_url` | دالة |
| `وارسيو_كابتور_هتب_كابتور_هتب` | `warcio.capture_http.capture_http` | دالة |
| `وارسيو_كلي_تشيكير` | `warcio.cli.checker` | دالة |
| `وارسيو_كلي_جلب_فيرسيون` | `warcio.cli.get_version` | دالة |
| `وارسيو_كلي_ريكومبريسور` | `warcio.cli.recompressor` | دالة |
| `وارسيو_كلي_مين` | `warcio.cli.main` | دالة |
| `وارسيو_كلي_يكستراكتور` | `warcio.cli.extractor` | دالة |
| `وارسيو_كلي_ينديكسير` | `warcio.cli.indexer` | دالة |
| `وارسيو_ليميتريدير_حد_ريدير` | `warcio.limitreader.LimitReader` | دالة |
| `وارسيو_ليميتريدير_حد_ريدير_أغلق` | `warcio.limitreader.LimitReader.close` | دالة |
| `وارسيو_ليميتريدير_حد_ريدير_اقرأ` | `warcio.limitreader.LimitReader.read` | دالة |
| `وارسيو_ليميتريدير_حد_ريدير_تيل` | `warcio.limitreader.LimitReader.tell` | دالة |
| `وارسيو_ليميتريدير_حد_ريدير_ريدلين` | `warcio.limitreader.LimitReader.readline` | دالة |
| `وارسيو_ليميتريدير_حد_ريدير_وراب_تدفق` | `warcio.limitreader.LimitReader.wrap_stream` | دالة |
| `وارسيو_واركوريتير_WARC_وريتير` | `warcio.warcwriter.WARCWriter` | دالة |
| `وارسيو_واركوريتير_WARC_وريتير_اكتب_ريكورد` | `warcio.warcwriter.WARCWriter.write_record` | دالة |
| `وارسيو_واركوريتير_أساس_WARC_وريتير` | `warcio.warcwriter.BaseWARCWriter` | دالة |
| `وارسيو_واركوريتير_أساس_WARC_وريتير_اكتب_ريكورد` | `warcio.warcwriter.BaseWARCWriter.write_record` | دالة |
| `وارسيو_واركوريتير_أساس_WARC_وريتير_اكتب_ريكويست_ريسبونس_زوج` | `warcio.warcwriter.BaseWARCWriter.write_request_response_pair` | دالة |
| `وارسيو_واركوريتير_بوفير_WARC_وريتير` | `warcio.warcwriter.BufferWARCWriter` | دالة |
| `وارسيو_واركوريتير_بوفير_WARC_وريتير_جلب_تدفق` | `warcio.warcwriter.BufferWARCWriter.get_stream` | دالة |
| `وارسيو_واركوريتير_بوفير_WARC_وريتير_جلب_كونتينتس` | `warcio.warcwriter.BufferWARCWriter.get_contents` | دالة |
| `وارسيو_واركوريتير_جزيبينج_غلاف` | `warcio.warcwriter.GzippingWrapper` | دالة |
| `وارسيو_واركوريتير_جزيبينج_غلاف_اكتب` | `warcio.warcwriter.GzippingWrapper.write` | دالة |
| `وارسيو_واركوريتير_جزيبينج_غلاف_فلوش` | `warcio.warcwriter.GzippingWrapper.flush` | دالة |
| `وارسيو_وتيلس_إلى_ناتيف_نص` | `warcio.utils.to_native_str` | دالة |
| `وارسيو_وتيلس_افتح` | `warcio.utils.open` | دالة |
| `وارسيو_وتيلس_افتح_ور_افتراضي` | `warcio.utils.open_or_default` | دالة |
| `وارسيو_وتيلس_ديجيستير` | `warcio.utils.Digester` | دالة |
| `وارسيو_وتيلس_ديجيستير_حدّث` | `warcio.utils.Digester.update` | دالة |
| `وارسيو_وتيلس_فسبيك_افتح` | `warcio.utils.fsspec_open` | دالة |
| `وارسيو_وتيلس_هيديرس_إلى_نص_هيديرس` | `warcio.utils.headers_to_str_headers` | دالة |
| `وارسيو_يكستراكتور_يكستراكتور` | `warcio.extractor.Extractor` | دالة |
| `وارسيو_يكستراكتور_يكستراكتور_يكستراكت` | `warcio.extractor.Extractor.extract` | دالة |
| `وارسيو_يكسيبتيونس_ارتشيف_حمّل_فيليد` | `warcio.exceptions.ArchiveLoadFailed` | دالة |
| `وارسيو_ينديكسير_ينديكسير` | `warcio.indexer.Indexer` | دالة |
| `وارسيو_ينديكسير_ينديكسير_بروسيس_فهرس_ينتري` | `warcio.indexer.Indexer.process_index_entry` | دالة |
| `وارسيو_ينديكسير_ينديكسير_بروسيس_كل` | `warcio.indexer.Indexer.process_all` | دالة |
| `وارسيو_ينديكسير_ينديكسير_بروسيس_واحد` | `warcio.indexer.Indexer.process_one` | دالة |
| `وارسيو_ينديكسير_ينديكسير_جلب_فيلد` | `warcio.indexer.Indexer.get_field` | دالة |
| `وارسيو_ارتشيفيتيراتور_BUFF_SIZE` | `warcio.archiveiterator.BUFF_SIZE` | ثابت |
| `وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_GZIP_ERR_MSG` | `warcio.archiveiterator.ArchiveIterator.GZIP_ERR_MSG` | ثابت |
| `وارسيو_ارتشيفيتيراتور_ارتشيف_مكرر_INC_ريكورد` | `warcio.archiveiterator.ArchiveIterator.INC_RECORD` | ثابت |
| `وارسيو_بوفيريدريديرس_BUFF_SIZE` | `warcio.bufferedreaders.BUFF_SIZE` | ثابت |
| `وارسيو_تيميوتيلس_ISO_DT` | `warcio.timeutils.ISO_DT` | ثابت |
| `وارسيو_تيميوتيلس_PAD_14_DOWN` | `warcio.timeutils.PAD_14_DOWN` | ثابت |
| `وارسيو_تيميوتيلس_PAD_14_UP` | `warcio.timeutils.PAD_14_UP` | ثابت |
| `وارسيو_تيميوتيلس_PAD_6_UP` | `warcio.timeutils.PAD_6_UP` | ثابت |
| `وارسيو_تيميوتيلس_PAD_MICRO` | `warcio.timeutils.PAD_MICRO` | ثابت |
| `وارسيو_تيميوتيلس_تيميستامب_14` | `warcio.timeutils.TIMESTAMP_14` | ثابت |
| `وارسيو_ريكوردبويلدير_BUFF_SIZE` | `warcio.recordbuilder.BUFF_SIZE` | ثابت |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_WARC_1_0` | `warcio.recordbuilder.RecordBuilder.WARC_1_0` | ثابت |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_WARC_1_1` | `warcio.recordbuilder.RecordBuilder.WARC_1_1` | ثابت |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_WARC_فيرسيون` | `warcio.recordbuilder.RecordBuilder.WARC_VERSION` | ثابت |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_ريفيسيت_بروفيل` | `warcio.recordbuilder.RecordBuilder.REVISIT_PROFILE` | ثابت |
| `وارسيو_ريكوردبويلدير_ريكورد_بويلدير_ريفيسيت_بروفيل_1_1` | `warcio.recordbuilder.RecordBuilder.REVISIT_PROFILE_1_1` | ثابت |
| `وارسيو_كابتور_هتب_BUFF_SIZE` | `warcio.capture_http.BUFF_SIZE` | ثابت |
| `وارسيو_وتيلس_BUFF_SIZE` | `warcio.utils.BUFF_SIZE` | ثابت |
| `وارسيو_وتيلس_HAS_فسبيك` | `warcio.utils.HAS_FSSPEC` | ثابت |
| `وارسيو_يكستراكتور_BUFF_SIZE` | `warcio.extractor.BUFF_SIZE` | ثابت |
| `وارسيو_يكستراكتور_يكستراكتور_READ_SIZE` | `warcio.extractor.Extractor.READ_SIZE` | ثابت |
