#include <stdio.h>
#include <mpi.h>

int main(int argc,char* argv[]){
int n=10;
int rank,size;
int arr[10]={2,77,45,18,7,264,183,23,55,90};
MPI_Init(&argc,&argv);
MPI_Comm_rank(MPI_COMM_WORLD,&rank);
MPI_Comm_size(MPI_COMM_WORLD,&size);
int chunks=n/size;
int start=chunks*rank;
int end;
if(rank==size-1){
end=n;
}
else{
end=start+chunks;
}
int local_max=arr[start];
for(int i=start;i<end;i++){
if(local_max<arr[i]){
local_max=arr[i];
}
}
int global_max;
MPI_Reduce(&local_max,&global_max,1,MPI_INT,MPI_MAX,0,MPI_COMM_WORLD);
if(rank==0){
printf("Largest Number is %d\n",global_max);
}
MPI_Finalize();
return 0;
}