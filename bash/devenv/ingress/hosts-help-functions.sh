function hosts-local_antidote {
   if [ "$(kubectl config current-context)" != "minikube" ]
   then
      echo "Set kube env to minikube first"
   else
      if [ "$1" == "" ]
      then
         ns="ingress_kong"
      else
         ns="$1"
      fi
      ip="$(kubectl -n $ns get svc kong-proxy -o custom-columns=IP:.spec.clusterIP --no-headers 2> /dev/null)"
      echo "namespace: $ns"
      echo "ip:        $ip"
      sudo sed -i -E "s/^\s*[0-9\.]+\s+([a-z\.]*(antidote|antdt)\.(me|dev))$/$ip \1/" /etc/hosts
   fi
}

