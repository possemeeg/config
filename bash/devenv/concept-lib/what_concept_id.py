from sys import argv

from concept.concept_uuid import concept_id_to_uuid

def main():
    if len(argv) <= 1:
        print('Need concept eg: patient:A02.1:present')
        return

    concept = argv[1]
    print(concept, '=', concept_id_to_uuid(concept))


if __name__ == '__main__':
    main()
