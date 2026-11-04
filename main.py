from web_scraper.export import Export
import time
domain='http://php.testsparker.com'

result= Export(domain)
start=time.perf_counter()
# result.get_nuclei_info(tech=True,vuln=False)
result.get_deep_features()
execute_time=time.perf_counter()-start
result.to_json()
print(f'Thời gian thực thi quét: {execute_time:.6f} giây')
