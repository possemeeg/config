import logging
from patient_store.store import PatientStore

ps = PatientStore(
        'seb',
        '<not my password>',
        'staging',
        logging
    )

if __name__ == "__main__":
    es = ps.es
    for idx in es.cat.indices(index=".watcher-history-*",h='index',s='index').split():
        idx_date = idx.split("-")[-1]
        year = idx_date.split(".")[0]
        if int(year) >= 2022:
            # can keep the indices from 2022
            break
        print(idx)
        es.indices.delete(index=idx)
